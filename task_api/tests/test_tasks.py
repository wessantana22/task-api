import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.mark.asyncio
async def test_create_task():
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        resp = await ac.post("/tasks/", json={"title": "Study Python"})
        
        assert resp.status_code == 200
        assert resp.json()["title"] == "Study Python"