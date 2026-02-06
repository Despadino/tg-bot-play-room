from pydantic import BaseModel


class Keyboard(BaseModel):
    text: str
    url: str
