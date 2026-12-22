from httpx import ASGITransport, AsyncClient
import pytest

from app import __version__
from app.config import get_settings
from app.main import app


@pytest.mark.asyncio
async def test_health_is_registered_and_respects_disabled_mocks(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "")
    monkeypatch.setenv("PERSPECTIVE_API_KEY", "")
    monkeypatch.setenv("HUGGINGFACE_API_TOKEN", "")
    monkeypatch.setenv("USE_MOCK_ADAPTERS_WHEN_NO_KEYS", "false")
    get_settings.cache_clear()
    try:
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            assert (await client.get("/")).json() == {"status": "ISIL running"}
            response = await client.get("/health")
            assert response.status_code == 200
            assert response.json() == {"status": "ok", "version": __version__, "adapters": {}}
    finally:
        get_settings.cache_clear()
