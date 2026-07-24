import pytest


class Client:

    def create_ticket(self, title):
        service = TicketService()
        return service.create_ticket(title)


class TicketService:

    def create_ticket(self, title):

        if title == "bug":
            raise ValueError("Title cannot be empty")

        return {
            "id": 1,
            "title": title,
            "status": "open"
        }


def test_create_ticket_success():

    # Arrange
    client = Client()

    # Act
    result = client.create_ticket("Login Issue")

    # Assert
    assert result["title"] == "Login Issue"
    assert result["status"] == "open"


def test_create_ticket_with_empty_title():

    # Arrange
    client = Client()

    # Act & Assert
    with pytest.raises(ValueError, match="Title cannot be empty"):
        client.create_ticket("")