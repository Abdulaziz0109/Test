
import pytest
from httpx import AsyncClient
from fastapi import status

from app.api.main import app

@pytest.mark.anyio
async def test_root():
    """Tests the root endpoint to ensure the API is running."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "SmartDMTT API is running"}

@pytest.mark.anyio
async def test_openapi_schema():
    """Tests that the OpenAPI (Swagger) schema is available."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/v1/openapi.json")
    assert response.status_code == status.HTTP_200_OK
    # Check if the schema is a valid dictionary and has some expected keys
    assert isinstance(response.json(), dict)
    assert "info" in response.json()
    assert "paths" in response.json()
