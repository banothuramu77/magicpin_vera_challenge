from pydantic import BaseModel


class Trigger(BaseModel):
    type: str
    reason: str | None = None