import pytest
from unittest.mock import AsyncMock

from app.exceptions.ticket import TicketNotFoundError
from app.services.ticket_service import TicketService

@pytest.mark.asyncio
async def test_delete_ticket_success(mock_db):

    # Arrange
    service = TicketService(mock_db)

    existing_ticket = AsyncMock()
    existing_ticket.id = 1
    existing_ticket.title = "Login"
    existing_ticket.priority = "high"

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=existing_ticket
    )

    service.repository.delete_ticket = AsyncMock(
        return_value=None
    )

    # Act
    result = await service.delete_ticket(1)

    # Assert
    assert result is True

    service.repository.get_ticket_by_id.assert_called_once_with(1)

    service.repository.delete_ticket.assert_called_once_with(
        existing_ticket
    )

@pytest.mark.asyncio
async def test_delete_medium_priority_ticket(mock_db):

    service = TicketService(mock_db)

    ticket = AsyncMock()
    ticket.id = 2
    ticket.priority = "medium"

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=ticket
    )

    service.repository.delete_ticket = AsyncMock()

    result = await service.delete_ticket(2)

    assert result is True

@pytest.mark.asyncio
async def test_delete_closed_ticket(mock_db):

    service = TicketService(mock_db)

    ticket = AsyncMock()
    ticket.id = 3
    ticket.status = "closed"

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=ticket
    )

    service.repository.delete_ticket = AsyncMock()

    result = await service.delete_ticket(3)

    assert result is True

@pytest.mark.asyncio
async def test_delete_first_ticket(mock_db):

    service = TicketService(mock_db)

    ticket = AsyncMock()
    ticket.id = 1

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=ticket
    )

    service.repository.delete_ticket = AsyncMock()

    result = await service.delete_ticket(1)

    assert result is True


@pytest.mark.asyncio
async def test_delete_large_ticket_id(mock_db):

    service = TicketService(mock_db)

    ticket = AsyncMock()
    ticket.id = 999999

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=ticket
    )

    service.repository.delete_ticket = AsyncMock()

    result = await service.delete_ticket(999999)

    assert result is True

@pytest.mark.asyncio
async def test_delete_ticket_with_assignee(mock_db):

    service = TicketService(mock_db)

    ticket = AsyncMock()
    ticket.id = 4
    ticket.assignee = "Haresh"

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=ticket
    )

    service.repository.delete_ticket = AsyncMock()

    result = await service.delete_ticket(4)

    assert result is True

@pytest.mark.asyncio
async def test_delete_ticket_not_found(mock_db):

    service = TicketService(mock_db)

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=None
    )

    with pytest.raises(TicketNotFoundError):

        await service.delete_ticket(100)


@pytest.mark.asyncio
async def test_delete_repository_exception(mock_db):

    service = TicketService(mock_db)

    ticket = AsyncMock()

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=ticket
    )

    service.repository.delete_ticket = AsyncMock(
        side_effect=Exception("Database Error")
    )

    with pytest.raises(Exception):

        await service.delete_ticket(1)


@pytest.mark.asyncio
async def test_delete_ticket_timeout(mock_db):

    service = TicketService(mock_db)

    ticket = AsyncMock()

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=ticket
    )

    service.repository.delete_ticket = AsyncMock(
        side_effect=TimeoutError()
    )

    with pytest.raises(TimeoutError):

        await service.delete_ticket(1)