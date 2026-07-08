from pydantic import BaseModel
from typing import Literal

class FuelRequest(BaseModel):
    user_uuid: str
    fuel: Literal["petrol", "diesel"]
    v: float
    t1: float
    t2: float