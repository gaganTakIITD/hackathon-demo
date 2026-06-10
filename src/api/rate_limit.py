"""
Token-bucket rate limiter middleware stub.

Token bucket was chosen over fixed-window because it smooths burst traffic:
a fixed window resets all capacity at a clock boundary, letting clients burst
the full quota twice in rapid succession across two windows. The token bucket
refills continuously, so burst headroom is consumed gradually and never
"resets" in a way that allows double-bursting.
"""

import time
from collections import defaultdict
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

# Tune these per environment via env vars in production.
BUCKET_CAPACITY = 10      # max tokens per client
REFILL_RATE = 1.0         # tokens added per second


class _Bucket:
    __slots__ = ("tokens", "last_refill")

    def __init__(self) -> None:
        self.tokens: float = BUCKET_CAPACITY
        self.last_refill: float = time.monotonic()

    def consume(self, *, capacity: float = BUCKET_CAPACITY, rate: float = REFILL_RATE) -> bool:
        now = time.monotonic()
        elapsed = now - self.last_refill
        self.tokens = min(capacity, self.tokens + elapsed * rate)
        self.last_refill = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False


class TokenBucketMiddleware(BaseHTTPMiddleware):
    """Stub: per-IP token-bucket rate limiter (in-memory, single process)."""

    def __init__(
        self,
        app,
        *,
        rate: float = REFILL_RATE,
        capacity: float = BUCKET_CAPACITY,
        excluded_paths: tuple[str, ...] = ("/health",),
    ) -> None:
        super().__init__(app)
        self._rate = rate
        self._capacity = capacity
        self._buckets: dict[str, _Bucket] = defaultdict(_Bucket)
        self._excluded = excluded_paths

    async def dispatch(self, request: Request, call_next) -> Response:
        if request.url.path in self._excluded:
            return await call_next(request)

        client_ip = request.client.host if request.client else "unknown"
        bucket = self._buckets[client_ip]

        if not bucket.consume(capacity=self._capacity, rate=self._rate):
            return Response(
                content='{"detail":"rate limit exceeded"}',
                status_code=429,
                media_type="application/json",
            )

        return await call_next(request)
