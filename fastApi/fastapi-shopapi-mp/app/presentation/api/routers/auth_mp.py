# app/presentation/api/routers/auth_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from fastapi import APIRouter, Depends, status

from app.application.use_cases.auth.login_mp import LoginUseCase
from app.application.use_cases.auth.register_detective_mp import RegisterDetectiveUseCase
from app.presentation.api.dependencies_mp import (
    get_login_use_case,
    get_register_use_case,
)
from app.presentation.api.schemas.auth_mp import (
    LoginIn,
    RegisterIn,
    TokenResponse,
)

router = APIRouter(prefix="/auth", tags=["auth"])


def _to_token_response(resultado) -> TokenResponse:
    return TokenResponse(
        access=resultado.access,
        refresh=resultado.refresh,
        detective_id=resultado.detective.id,
        username=resultado.detective.username,
        email=resultado.detective.email,
        is_staff=resultado.detective.is_staff,
    )


@router.post("/register/", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(
    payload: RegisterIn,
    use_case: RegisterDetectiveUseCase = Depends(get_register_use_case),
) -> TokenResponse:
    resultado = use_case.execute(payload.username, payload.email, payload.password, payload.password2)
    return _to_token_response(resultado)


@router.post("/login/", response_model=TokenResponse)
def login(
    payload: LoginIn,
    use_case: LoginUseCase = Depends(get_login_use_case),
) -> TokenResponse:
    resultado = use_case.execute(payload.username, payload.password)
    return _to_token_response(resultado)
