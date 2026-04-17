from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Backend Codex API"
    app_env: str = "development"
    app_host: str = "127.0.0.1"
    app_port: int = 8000
    database_url: str = "sqlite:///./app.db"
    secret_key: str = "change-this-secret-key"
    access_token_expire_minutes: int = 60
    reset_token_expire_minutes: int = 30
    default_admin_email: str = "admin@example.com"
    default_admin_password: str = "Admin123*"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
