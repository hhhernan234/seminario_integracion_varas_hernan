# app/presentation/api/routers/auth_mp.py
# Expediente policial — a cargo del Detective Hernán Varas
from fastapi import APIRouter, Depends, status

from app.application.use_cases.auth.login_mp import LoginUseCase
from app.application.use_cases.auth.logout_mp import LogoutUseCase
from app.application.use_cases.auth.refresh_token_mp import RefreshTokenUseCase
from app.application.use_cases.auth.register_detective_mp import RegisterDetectiveUseCase
from app.application.use_cases.auth.verify_token_mp import VerifyTokenUseCase
from app.domain.entities.detective_mp import Detective
from app.presentation.api.dependencies_mp import (
    get_current_detective,
    get_login_use_case,
    get_logout_use_case,
    get_refresh_token_use_case,
    get_register_use_case,
    get_verify_token_use_case,
)
from app.presentation.api.schemas.auth_mp import (
    LoginIn,
    LogoutIn,
    RegisterIn,
    TokenRefreshIn,
    TokenRefreshOut,
    TokenResponse,
    TokenVerifyIn,
)
from app.presentation.api.schemas.detective_mp import DetectiveOut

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


@router.get("/me/", response_model=DetectiveOut)
def me(detective: Detective = Depends(get_current_detective)) -> Detective:
    return detective


@router.post("/token/refresh/", response_model=TokenRefreshOut)
def refresh_token(
    payload: TokenRefreshIn,
    use_case: RefreshTokenUseCase = Depends(get_refresh_token_use_case),
) -> TokenRefreshOut:
    resultado = use_case.execute(payload.refresh)
    return TokenRefreshOut(access=resultado.access, refresh=resultado.refresh)


@router.post("/token/verify/", status_code=status.HTTP_200_OK)
def verify_token(
    payload: TokenVerifyIn,
    use_case: VerifyTokenUseCase = Depends(get_verify_token_use_case),
) -> dict:
    use_case.execute(payload.token)
    return {}


@router.post("/logout/", response_model=None)
def logout(
    payload: LogoutIn,
    detective: Detective = Depends(get_current_detective),
    use_case: LogoutUseCase = Depends(get_logout_use_case),
) -> dict:
    mensaje = use_case.execute(payload.refresh)
    return {"message": mensaje}
