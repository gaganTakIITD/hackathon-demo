import os

from fastapi import FastAPI

from src.api.health import router as health_router
from src.api.rate_limit import TokenBucketMiddleware

app = FastAPI(title="devnedrameen-demo", version="0.1.0")

app.add_middleware(
    TokenBucketMiddleware,
    rate=float(os.environ.get("RATE_LIMIT_RPS", "10")),
    capacity=float(os.environ.get("RATE_LIMIT_BURST", "20")),
)

app.include_router(health_router)
