from typing import Optional

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class UserUpdate(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        alias_generator=to_camel,  
        populate_by_name=True
    )

    name: Optional[str] = None
    surname: Optional[str] = None
    patronymic: Optional[str] = None

    tg_code: Optional[int] = None
