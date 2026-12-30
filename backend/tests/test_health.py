import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
async def test_health_check():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "orbit-engine"


@pytest.mark.asyncio
async def test_version_check():
    """Verify version endpoint returns correct version info."""
    from app.core.config import get_settings

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/version")
    assert response.status_code == 200
    data = response.json()
    assert data["version"] == get_settings().app_version
    assert data["service"] == "orbit-engine"


@pytest.mark.asyncio
async def test_health_ready():
    """Verify health/ready endpoint returns ready status."""
    from app.core.config import get_settings

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/v1/health/ready")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ready"
    assert data["service"] == "orbit-engine"
    assert data["database"] == "connected"
