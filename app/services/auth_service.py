from datetime import datetime, timedelta, timezone

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import (
    create_access_token,
    create_reset_token,
    decode_token,
    get_password_hash,
    verify_password,
)
from app.models.user import PasswordResetToken, User
from app.schemas.auth import ForgotPasswordResponse, UserCreate


def create_user(db: Session, payload: UserCreate) -> User:
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="El usuario ya existe.")

    user = User(
        email=payload.email,
        full_name=payload.full_name,
        hashed_password=get_password_hash(payload.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> str:
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales invalidas.")
    return create_access_token(str(user.id))


def forgot_password(db: Session, email: str) -> ForgotPasswordResponse:
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return ForgotPasswordResponse(message="Si el correo existe, recibira instrucciones para restablecer su contrasena.")

    token = create_reset_token(str(user.id))
    settings = get_settings()
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=settings.reset_token_expire_minutes)

    reset_entry = PasswordResetToken(user_id=user.id, token=token, expires_at=expires_at)
    db.add(reset_entry)
    db.commit()

    return ForgotPasswordResponse(
        message="Token de recuperacion generado. En produccion este valor debe enviarse por correo.",
        reset_token=token,
    )


def reset_password(db: Session, token: str, new_password: str) -> None:
    payload = decode_token(token, "reset")
    token_entry = db.query(PasswordResetToken).filter(PasswordResetToken.token == token).first()
    if not token_entry or token_entry.used:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Token invalido.")
    expires_at = token_entry.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    if expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Token expirado.")

    user = db.query(User).filter(User.id == int(payload["sub"])).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado.")

    user.hashed_password = get_password_hash(new_password)
    token_entry.used = True
    db.commit()


def create_default_admin(db: Session) -> None:
    settings = get_settings()
    existing = db.query(User).filter(User.email == settings.default_admin_email).first()
    if existing:
        return

    admin = User(
        email=settings.default_admin_email,
        full_name="Administrador",
        hashed_password=get_password_hash(settings.default_admin_password),
    )
    db.add(admin)
    db.commit()
