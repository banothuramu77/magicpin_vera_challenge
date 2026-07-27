from pydantic import BaseModel
from typing import Dict, List, Optional


class Merchant(BaseModel):
    identity: Dict = {}
    performance: Dict = {}
    offers: List = []