"""띵동 FastAPI 진입점 (현재 미사용 — 골격만 유지).

MVP는 웹(Next.js)에서 Supabase를 직접 호출하고, Claude 검증도 Next.js
서버 라우트/액션에서 직접 수행하는 구조로 수렴했다. 이 서버는 지금 어떤
웹 경로에서도 호출되지 않으며, 아래 책임들은 보류 상태다(CLAUDE.md 참고).

- (보류) 영수증 OCR + Claude 검증 → 웹으로 이동
- (보류) 카카오 알림톡 발송
- (보류) 혜택 정보 크롤링 스케줄링

실제로 무거운 작업/외부 연동이 필요해지면 RFC로 라우터를 되살린다.
health check + config + supabase admin client 골격만 남겨둔다.
"""
from __future__ import annotations

from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routers import health


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    yield


app = FastAPI(
    title="띵동 API",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
