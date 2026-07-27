from pydantic import BaseModel
from typing import Dict


class Customer(BaseModel):
    data: Dict = {}