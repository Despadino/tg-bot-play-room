from app.db.postgresql.base import Base

from app.models.user.model import User
from app.models.tg.model import TG

__all__ = ["Base", "User", "TGUser"]

