from fastapi.testclient import TestClient
from fastapi import FastAPI
from src.api.health import router


def _make_app() -> FastAPI:
    app = FastAPI()
    app.include_router(router)
    return app


client = TestClient(_make_app())


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "devnedrameen-demo"}
