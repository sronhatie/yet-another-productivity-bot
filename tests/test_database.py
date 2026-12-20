from yet_another_productivity_bot.database import Database

def test_initial_connection_is_none():
    # Arrange
    db = Database()

    # Act - happens in __init__

    # Assert
    assert db.connection is None
