
import os
import pytest

# This MUST happen before any app module is imported
os.environ.setdefault("DATABASE_URL", "sqlite://:memory:")

from tortoise import Tortoise

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"

@pytest.fixture(scope="session", autouse=True)
async def init_db():
    await Tortoise.init(
        db_url="sqlite://:memory:",
        modules={"models": ["app.models"]},
    )
    await Tortoise.generate_schemas()
    yield
    await Tortoise.close_connections()
