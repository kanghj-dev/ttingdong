# 띵동 FastAPI 보조 서버 (현재 미사용 — 골격만 유지)

> ⚠️ MVP는 웹(Next.js)에서 Supabase 직접 호출 + Next.js 서버 라우트/액션에서 Claude 직접 호출로 수렴했다.
> 이 서버는 지금 어떤 웹 경로에서도 호출되지 않으며, `health check + config + supabase admin client` 골격만 남아 있다.
> OCR·알림톡·크롤링 등은 보류 상태다. 실제로 필요해지면 RFC로 되살린다. 자세한 경계는 루트 [CLAUDE.md](../../CLAUDE.md) 참고.

## 개발

```bash
cd apps/api
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp ../../.env.example .env

uvicorn app.main:app --reload --port 8000
```

## 테스트

```bash
pytest
ruff check .
mypy app
```

## 디렉터리

```
app/
├── core/        # config, supabase admin client
├── routers/    # HTTP 라우터 (현재 health 뿐)
├── services/   # (보류) 외부 API 호출 자리 — 현재 비어 있음
└── workers/    # (보류) 백그라운드 작업 자리 — 현재 비어 있음
tests/
```
