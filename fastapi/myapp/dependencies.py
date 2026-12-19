from typing import Annotated
from collections.abc import AsyncGenerator
from urllib.parse import urlencode

from fastapi import Depends, Request
from fastapi.responses import RedirectResponse

from sqlalchemy.ext.asyncio import AsyncSession

from .database import DatabaseSession
from .models import User


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with DatabaseSession() as session:
        yield session

Database = Annotated[AsyncSession, Depends(get_db)]


def get_redirect_url(request: Request):
    url = request.url.path
    if request.url.query:
        url += f"?{request.url.query}"
    return f"/auth/login?{urlencode({"next": url})}"


async def get_current_user(request: Request, db: Database) -> User:
    user_id = request.session.get("user_id")
    if user_id is not None:
        user = await db.get(User, user_id)
        return user
    return None


CurrentUser = Annotated[User, Depends(get_current_user)]


async def user_required(user: CurrentUser):
    if user is None:
        return RedirectResponse(url = get_redirect_url(request))
    return user


RequireUser = Annotated[User, Depends(user_required)]