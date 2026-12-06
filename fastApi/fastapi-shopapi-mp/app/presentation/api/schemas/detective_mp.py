# app/presentation/api/schemas/detective_mp.py
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DetectiveOut(BaseModel):
    id: int
    username: str
    email: str
    first_name: str
    last_name: str
    is_staff: bool
    is_active: bool
    date_joined: datetime

    model_config = ConfigDict(from_attributes=True)
