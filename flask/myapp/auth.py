from flask import Blueprint
from flask import request, session, g

from .extensions import db
from .models import User, UserProxy


def login(user):
    """Create or update the local user, open a session, and link any PGT IOU."""
    # Retrieve user from db
    q = db.session.execute(
        db.select(User).where(User.username == user.username)
    )

    db_user = q.scalar_one_or_none()

    if not db_user:
        # Create user if not exist in database
        db_user = User()
        db_user.username = user.username
        db_user.email = user.attrs["mail"]
        db.session.add(db_user)
        db.session.commit()
    else:
        # Update email if user exist
        db_user.email = user.attrs["mail"]
        db.session.commit()

    # Store user id in session
    session["user_id"] = db_user.id

    # Save or associate pgt_iou if present in user
    if user.proxy_granting_ticket is not None:
        session["user_pgt"] = user.proxy_granting_ticket

        q = db.session.execute(
            db.select(UserProxy).where(
                UserProxy.pgt_iou == user.proxy_granting_ticket
            )
        )

        # Create a new proxy entry or link the existing one to this user
        db_proxy = q.scalar_one_or_none()
        if not db_proxy:
            db_proxy = UserProxy()
            db_proxy.user_id = db_user.id
            db_proxy.pgt_iou = user.proxy_granting_ticket
            db.session.add(db_proxy)
            db.session.commit()
        else:
            db_proxy.user_id = db_user.id
            db.session.commit()


def logout():
    """Clear user and CAS proxy data from the session."""
    session.pop("user_id", None)
    session.pop("user_pgt", None)


def is_logged():
    """Return True if a local user is loaded on the current request context."""
    return getattr(g, "user", None) is not None


def validate_user(user):
    """Validate whether a CAS-authenticated user is allowed to log in."""
    return True


def save_pgt(pgt_iou, pgt_id):
    """Store or update the PGT ID associated with a given PGT IOU."""
    # Look up an existing proxy entry by pgt_iou
    q = db.session.execute(
        db.select(UserProxy).where(
            UserProxy.pgt_iou == pgt_iou
        )
    )

    db_proxy = q.scalar_one_or_none()
    if not db_proxy:
        db_proxy = UserProxy()
        db_proxy.pgt_iou = pgt_iou
        db_proxy.pgt_id = pgt_id
        db.session.add(db_proxy)
        db.session.commit()
    else:
        db_proxy.pgt_id = pgt_id
        db.session.commit()


def get_user_pgt(user):
    """Return the PGT ID associated with the given user and current session, if any."""
    if not "user_pgt" in session:
        return None
    
    pgt_iou = session["user_pgt"]

    # Match both the session's pgt_iou and the authenticated user's ID
    q = db.session.execute(
        db.select(UserProxy).where(
            UserProxy.pgt_iou == pgt_iou,
            UserProxy.user_id == user.id
        )
    )

    db_proxy = q.scalar_one_or_none()
    if db_proxy is not None:
        return db_proxy.pgt_id

    return None

# ---

bp = Blueprint("auth:middleware", __name__)

@bp.before_app_request
def set_user_before_request():
    """Load the authenticated user from the session into `g.user` before each request."""
    user_id = session["user_id"] if "user_id" in session else None

    g.user = None
    if user_id is not None:
        # Retrieve user from db
        q = db.session.execute(
            db.select(User).where(User.id == user_id)
        )

        db_user = q.scalar_one_or_none()

        # Set g.user if user exist, if not logout
        if db_user is not None:
            g.user = db_user
        else:
            logout()