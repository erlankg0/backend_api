from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET: str = Field(min_length=32)
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=15, gt=0)
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=30, gt=0)
    IS_DEV: bool = False
    COOKIE_SECURE: bool | None = None
    COOKIE_SAMESITE: Literal["lax", "strict", "none"] | None = None
    CORS_ORIGINS: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])

    @property
    def secure_cookies(self) -> bool:
        if self.cookie_samesite == "none":
            return True
        if self.COOKIE_SECURE is not None:
            return self.COOKIE_SECURE
        return not self.IS_DEV

    @property
    def cookie_samesite(self) -> Literal["lax", "strict", "none"]:
        if self.COOKIE_SAMESITE is not None:
            return self.COOKIE_SAMESITE
        return "lax" if self.IS_DEV else "none"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
