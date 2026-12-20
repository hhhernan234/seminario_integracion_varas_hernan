# app/application/use_cases/auth/dtos_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from dataclasses import dataclass

from app.domain.entities.detective_mp import Detective


@dataclass
class AuthResult:
    detective: Detective
    access: str
    refresh: str
