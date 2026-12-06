# app/presentation/api/routers/debug_mp.py
from datetime import datetime, timezone

from fastapi import APIRouter

from app.presentation.api.schemas.detective_mp import DetectiveOut

router = APIRouter(tags=["debug"])


@router.get("/_debug/detectives-sample/", response_model=DetectiveOut)
def detectives_sample() -> DetectiveOut:
    return DetectiveOut(
        id=999,
        username="hernan_varas",
        email="hernan.varas@policia.test",
        first_name="Hernán",
        last_name="Varas",
        is_staff=True,
        is_active=True,
        date_joined=datetime.now(timezone.utc),
    )
