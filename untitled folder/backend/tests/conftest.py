import pytest
import pytest_asyncio   
from httpx import AsyncClient, ASGITransport
from app.main import app 

@pytest_asyncio.fixture 
async def client():
    """Fixture khởi tạo AsyncClient giả lập cho test"""
    async with AsyncClient(
        transport=ASGITransport(app=app), 
        base_url="http://test"
    ) as ac:
        yield ac