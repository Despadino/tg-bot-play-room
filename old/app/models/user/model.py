import uuid
from typing import Optional

from sqlalchemy import UUID, Boolean, Enum, ForeignKey, String, Integer
from sqlalchemy.dialects.postgresql import BYTEA
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enum import UserRoleEnum
from app.db.postgresql.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(UUID, primary_key=True, default=uuid.uuid4)

    name: Mapped[str] = mapped_column(String)
    surname: Mapped[str] = mapped_column(String)
    patronymic: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    username: Mapped[str] = mapped_column(String(255), unique=True)
    password: Mapped[BYTEA] = mapped_column(type_=BYTEA(1024))
    role: Mapped[UserRoleEnum] = mapped_column(Enum(UserRoleEnum), nullable=False)

    tg_code: Mapped[int] = mapped_column(Integer, nullable=True, unique=True)

    is_archive: Mapped[str] = mapped_column(Boolean, nullable=False, default=False)

    tg = relationship(
        "TG",
        back_populates="user",
        lazy="select",
    )
