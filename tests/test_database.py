import pytest

from yet_another_productivity_bot.database import Database


def test_initial_connection_is_none():
    # Arrange
    db = Database()

    # Act - happens in __init__

    # Assert
    assert db.connection is None


@pytest.mark.asyncio
async def test_connect_establishes_connection():
    # Arrange
    db = Database(":memory:")

    # Act
    await db.connect()

    # Assert
    try:
        assert db.connection is not None
    finally:
        await db.close()


@pytest.mark.asyncio
async def test_close_resets_connection():
    # Arrange
    db = Database(":memory:")
    await db.connect()

    # Act
    await db.close()

    # Assert
    assert db.connection is None


@pytest.mark.asyncio
async def test_close_without_connection():
    # Arrange
    db = Database()

    # Act
    await db.close()

    # Assert
    assert db.connection is None


@pytest.mark.asyncio
async def test_close_twice():
    # Arrange
    db = Database(":memory:")
    await db.connect()

    # Act
    await db.close()
    await db.close()

    # Assert
    assert db.connection is None
