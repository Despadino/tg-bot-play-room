from app.db.postgresql.abstract_repo import AbstractRepository

from .model import TGUser


class TGUserRepository(AbstractRepository):
    model = TGUser
