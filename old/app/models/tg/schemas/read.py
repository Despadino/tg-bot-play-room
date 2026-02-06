from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel

from app.core.enum import UserRoleEnum


class TGUserRead(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        alias_generator=to_camel,
        populate_by_name=True,
    )

    id: UUID
    telegram_id: int
    user_id: Optional[UUID] = None

    username: Optional[str] = None

    first_name: str
    last_name: Optional[str] = None

    language_code: str

    is_archive: bool
