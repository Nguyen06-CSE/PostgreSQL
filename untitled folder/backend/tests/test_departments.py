# tests/test_departments.py
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_department(client: AsyncClient):
    response = await client.post("/api/v1/endpoints/departments/", json={"code": "EE", "name": "Điện tử"})
    assert response.status_code == 200