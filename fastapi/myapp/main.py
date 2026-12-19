from typing import Annotated

from contextlib import asynccontextmanager
from starlette.middleware.sessions import SessionMiddleware

from fastapi import FastAPI, Request
from fastapi import Depends

from fastapi.exceptions import HTTPException
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from sqlalchemy import select

from pycas_sso.apps.fastapi.deps import (
    CASAuthenticatedUser,
    CASServiceAuthentication,
    CASProxyAuthentication
)

from pycas_sso.apps.fastapi import setup_pycas
from pycas_sso.apps.fastapi.utils import get_proxy_ticket
from pycas_sso.apps.fastapi.urls import get_login_url, get_logout_url
from pycas_sso.apps.fastapi.config import get_settings

from .database import ModelBase, engine
from .models import User, UserProxy
from .dependencies import Database, CurrentUser, RequireUser

from .config import cas_settings

# ===========================

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(ModelBase.metadata.create_all)
    yield
    await engine.dispose()

app = FastAPI(lifespan = lifespan)

app.add_middleware(
    SessionMiddleware,
    secret_key = '27eMozub48YbcmFPOhFZiFgTY8XWoRw5',
    https_only = False,
    same_site = 'lax'
)

setup_pycas(app, settings = cas_settings)

# ---------------------------

templates = Jinja2Templates(directory = "myapp/templates")

# ---------------------------

@app.get("/")
async def homepage(request:  Request, user: CurrentUser):
    return templates.TemplateResponse(
        request = request,
        name = "homepage.html",
        context = {
            "user": user
        }
    )


@app.get("/auth/login")
async def login(request: Request, next: str|None = None):
    return RedirectResponse(
        url = await get_login_url(request)
    )


@app.get("/auth/redirect")
async def login_redirect(
    request: Request,
    db: Database, 
    user: Annotated[CASAuthenticatedUser, Depends(CASServiceAuthentication())],
    next: str | None = None
):
    """
    The page the user is redirected to after logging in via the CAS form.
    Validates the ticket received in the parameter and connects the user 
    to the application. If the user does not exist in the application, 
    it adds them. 

    Also retrieves and stores the pgtIou transmitted by the CAS provider 
    and associates it with the user.
    """
    # The user's information is retrieved from the database.
    q = await db.execute(
        select(User).where(User.username == user.username)
    )
    db_user = q.scalar_one_or_none()

    if not db_user:
        # If the user does not exist, it creates a new user account
        db_user = User()
        db_user.username = user.username
        db_user.email = user.attrs["mail"]
        db.add(db_user)
        await db.commit()
    else:
        # If the user account exists, the email address is updated
        db_user.email = user.attrs["mail"]
        await db.commit()

    # The user is logged into the application, 
    # and their user ID is stored in the session
    request.session["user_id"] = db_user.id

    # Saves the PGT and associates it with the user
    if user.pgt_iou is not None:
        request.session["user_pgt"] = user.pgt_iou

        q = await db.execute(
            select(UserProxy).where(
                UserProxy.pgt_iou == user.pgt_iou
            )
        )

        db_proxy = q.scalar_one_or_none()
        if not db_proxy:
            db_proxy = UserProxy()
            db_proxy.user_id = db_user.id
            db_proxy.pgt_iou = user.pgt_iou
            db.add(db_proxy)
            await db.commit()
        else:
            db_proxy.user_id = db_user.id
            await db.commit()

    # The user is redirected to next or homepage.
    if next is not None and len(next) > 0:
        return RedirectResponse(url = next)
    return RedirectResponse(url = '/')


@app.get("/auth/callback")
async def login_callback(db: Database, pgtIou: str, pgtId: str):
    """
    Retrieves the PGP sent by the CAS provider and stores it in the database.
    """
    q = await db.execute(
        select(UserProxy).where(UserProxy.pgt_iou == pgtIou)
    )

    db_proxy = q.scalar_one_or_none()
    if db_proxy is None:
        db_proxy = UserProxy()
        db_proxy.pgt_iou = pgtIou
        db_proxy.pgt_id = pgtId
        db.add(db_proxy)
        await db.commit()
    else:
        db_proxy.pgt_id = pgtId
        await db.commit()


@app.get("/auth/logout")
async def logout(request: Request, user: RequireUser):
    """
    Disconnects the user from the application and then 
    redirects them to CAS to complete the CAS logout
    """
    # Disconnecting the user from the application
    request.session.pop("user_id", None)
    request.session.pop("user_pgt", None)

    # CAS logout for the user
    return RedirectResponse(url = await get_logout_url(request))


@app.get("/protected")
async def protected(request: Request, user: RequireUser):
    return templates.TemplateResponse(
        request = request,
        name = "protected.html",
        context = {
            "user": user
        }
    )


@app.get("/api/proxy/ticket")
async def proxy_ticket(request: Request, db: Database, user: RequireUser):
    """
    Retrieves a Proxy Ticket from the CAS provider using the associated
    PGT for the user.
    """
    pgt_iou = request.session.get("user_pgt")
    
    if pgt_iou is None:
        raise HTTPException(400, "Connected user doesn't have PGT associated.")

    q = await db.execute(
        select(UserProxy).where(
            UserProxy.pgt_iou == pgt_iou,
            UserProxy.user_id == user.id
        )
    )

    db_proxy = q.scalar_one_or_none()
    if db_proxy is not None:
        settings = get_settings(request)

        pt = await get_proxy_ticket(
            request,
            db_proxy.pgt_id,
            settings.cas_service_url
        )

        return JSONResponse({ "proxy_ticket": pt })

    raise HTTPException(400, "Connected user doesn't have PGT associated.")


@app.get("/api/proxy/protected")
async def proxy_protected(
    db: Database,
    user: Annotated[CASAuthenticatedUser, Depends(CASProxyAuthentication())]
):
    """
    Validates the Proxy Ticket received via headers and returns the
    corresponding user.
    """
    q = await db.execute(
        select(User).where(
            User.username == user.username
        )
    )

    db_user = q.scalar_one_or_none()
    if db_user is not None:
        return JSONResponse({ 
            "user_id": db_user.id,
            "username": db_user.username
        })

    raise HTTPException(401, "Proxy Ticket is valid but user is not.")