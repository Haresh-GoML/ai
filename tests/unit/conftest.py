import pytest
from unittest.mock import AsyncMock
from sqlalchemy.ext.asyncio import AsyncSession


@pytest.fixture
def mock_db():
    """
    Mock AsyncSession for unit tests.
    """
    return AsyncMock(spec=AsyncSession)