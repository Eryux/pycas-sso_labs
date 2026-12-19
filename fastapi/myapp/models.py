from datetime import datetime

from sqlalchemy import String, DateTime, ForeignKey, Index
from sqlalchemy import func as db_func
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from .database import ModelBase


class User(ModelBase):

    __tablename__ = "auth_user"

    id: Mapped[int] = mapped_column(primary_key = True, autoincrement = True)

    username: Mapped[str] = mapped_column(String(48))

    email: Mapped[str | None] = mapped_column(String(124))


class UserProxy(ModelBase):

    id: Mapped[int] = mapped_column(primary_key = True, autoincrement = True)

    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("auth_user.id", ondelete = "CASCADE")
    )

    pgt_iou: Mapped[str] = mapped_column(String(254))

    pgt_id: Mapped[str | None] = mapped_column(String(254))

    date_added: Mapped[datetime] = mapped_column(
        DateTime(timezone = False),
        server_default = db_func.now()
    )

    __tablename__ = "auth_user_proxy"

    __table_args__ = (
        Index("idx_auth_user_proxy_pgt_iou", "pgt_iou"),
    )