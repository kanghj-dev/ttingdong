"""환경 변수 로딩.

.env 파일은 apps/api/.env 또는 프로세스 환경에서 주입된다.
SUPABASE_SECRET_KEY 같은 비밀값은 절대 클라이언트에 노출 금지.
"""
from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Supabase (신규 키 체계: sb_publishable_... / sb_secret_...)
    # 골격 유지용. OCR/Claude/알림톡/크롤링 관련 설정은 해당 기능을 되살릴 때 함께 추가한다.
    supabase_url: str = Field(..., alias="NEXT_PUBLIC_SUPABASE_URL")
    supabase_secret_key: str = Field(..., alias="SUPABASE_SECRET_KEY")

    # CORS — Next.js 개발/배포 origin
    cors_allow_origins: list[str] = Field(
        default_factory=lambda: ["http://localhost:3000"],
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]


settings = get_settings()
