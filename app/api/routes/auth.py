from typing import Annotated

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.schemas.auth import (
    ForgotPasswordRequest,
    ForgotPasswordResponse,
    LoginRequest,
    ResetPasswordRequest,
    TokenResponse,
    UserCreate,
    UserRead,
)
from app.services import auth_service
from app.utils.dependencies import DbSession, get_current_user

router = APIRouter()


@router.post(
    "/register",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
    summary="Registra un usuario",
)
def register(payload: UserCreate, db: DbSession) -> UserRead:
    return auth_service.create_user(db, payload)


@router.post("/login", response_model=TokenResponse, summary="Autentica un usuario")
def login(payload: LoginRequest, db: DbSession) -> TokenResponse:
    access_token = auth_service.authenticate_user(db, payload.email, payload.password)
    return TokenResponse(access_token=access_token)


@router.get("/me", response_model=UserRead, summary="Obtiene el usuario autenticado")
def me(current_user: Annotated[UserRead, Depends(get_current_user)]) -> UserRead:
    return current_user


@router.post(
    "/forgot-password",
    response_model=ForgotPasswordResponse,
    summary="Solicita recuperacion de contrasena",
)
def forgot_password(payload: ForgotPasswordRequest, db: DbSession) -> ForgotPasswordResponse:
    return auth_service.forgot_password(db, payload.email)


@router.post(
    "/reset-password",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Restablece la contrasena con token",
)
def reset_password(payload: ResetPasswordRequest, db: DbSession) -> Response:
    auth_service.reset_password(db, payload.token, payload.new_password)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
