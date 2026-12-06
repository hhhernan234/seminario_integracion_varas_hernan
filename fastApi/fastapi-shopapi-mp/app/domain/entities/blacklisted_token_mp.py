# app/domain/entities/blacklisted_token_mp.py
from dataclasses import dataclass
from datetime import datetime


@dataclass
class BlacklistedToken:
    id: int | None
    jti: str
    blacklisted_at: datetime | None = None
