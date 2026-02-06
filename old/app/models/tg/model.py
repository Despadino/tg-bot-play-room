import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import (
    UUID,
    BigInteger,
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.db.postgresql.base import Base
from app.models.user.model import User


class TG(Base):
    __tablename__ = "tg"

    id: Mapped[UUID] = mapped_column(UUID, primary_key=True, default=uuid.uuid4)
    telegram_id: Mapped[int] = mapped_column(
        BigInteger, unique=True, nullable=False, index=True
    )
    user_id: Mapped[Optional[UUID]] = mapped_column(
        ForeignKey("users.id"), nullable=True
    )

    username: Mapped[Optional[str]] = mapped_column(
        String(32), nullable=True, index=True
    )
    first_name: Mapped[str] = mapped_column(String(64), nullable=False)
    last_name: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    language_code: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)

    is_archive: Mapped[str] = mapped_column(Boolean, nullable=False, default=False)

    user = relationship("User", back_populates="tg")
