from pydantic import BaseModel
from typing import Dict


class ContextRequest(BaseModel):

    scope: str

    context_id: str

    version: int

    payload: Dict

    delivered_at: str