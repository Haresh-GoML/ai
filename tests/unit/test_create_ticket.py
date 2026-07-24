import pytest
from unittest.mock import AsyncMock
from pydantic import ValidationError
from app.schemas.ticket import TicketCreate
from app.services.ticket_service import TicketService
from tests.test_data import (
    VALID_TICKET,
    SECOND_TICKET,
    LOW_PRIORITY_TICKET,
    INVALID_TICKET_SHORT_TITLE,
    INVALID_TICKET_LONG_TITLE,
)

@pytest.mark.asyncio
async def test_create_ticket_success(mock_db):

    # Arrange
    service = TicketService(mock_db)

    request = TicketCreate(**VALID_TICKET)

    created_ticket = AsyncMock()
    created_ticket.id = 1
    created_ticket.title = request.title
    created_ticket.priority = request.priority

    service.repository.create_ticket = AsyncMock(
        return_value=created_ticket
    )

    # Act
    result = await service.create_ticket(request)

    # Assert
    assert result.id == 1
    assert result.title == "Login"
    assert result.priority == "high"

    service.repository.create_ticket.assert_called_once_with(request)




@pytest.mark.asyncio
@pytest.mark.parametrize(
    "payload",
    [
        SECOND_TICKET,
        LOW_PRIORITY_TICKET,
    ],
)
async def test_create_ticket_multiple_inputs(
    mock_db,
    payload,
):

    service = TicketService(mock_db)

    request = TicketCreate(**payload)

    created_ticket = AsyncMock()
    created_ticket.id = 10
    created_ticket.title = request.title
    created_ticket.priority = request.priority

    service.repository.create_ticket = AsyncMock(
        return_value=created_ticket
    )

    result = await service.create_ticket(request)

    assert result.title == request.title
    assert result.priority == request.priority

    service.repository.create_ticket.assert_called_once_with(request)

@pytest.mark.asyncio
async def test_create_ticket_minimum_title(mock_db):

    service = TicketService(mock_db)

    request = TicketCreate(
        title="ABC",
        priority="high",
    )

    created_ticket = AsyncMock()
    created_ticket.id = 5
    created_ticket.title = request.title
    created_ticket.priority = request.priority

    service.repository.create_ticket = AsyncMock(
        return_value=created_ticket
    )

    result = await service.create_ticket(request)

    assert result.title == "ABC"

@pytest.mark.asyncio
async def test_create_ticket_maximum_title(mock_db):

    service = TicketService(mock_db)

    request = TicketCreate(
        title="ABCDEFGHIJ",
        priority="medium",
    )

    created_ticket = AsyncMock()
    created_ticket.id = 6
    created_ticket.title = request.title
    created_ticket.priority = request.priority

    service.repository.create_ticket = AsyncMock(
        return_value=created_ticket
    )

    result = await service.create_ticket(request)

    assert result.title == "ABCDEFGHIJ"


def test_create_ticket_short_title():

    with pytest.raises(ValueError):
        TicketCreate(**INVALID_TICKET_SHORT_TITLE)


def test_create_ticket_long_title():
    with pytest.raises(ValidationError):
        TicketCreate(**INVALID_TICKET_LONG_TITLE)

def test_create_ticket_invalid_priority():

    with pytest.raises(ValueError):

        TicketCreate(
            title="Login",
            priority="urgent",
        )