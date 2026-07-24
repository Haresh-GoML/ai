import pytest
from unittest.mock import AsyncMock

from app.exceptions.ticket import (
    TicketClosedError,
    TicketNotFoundError,
)
from app.schemas.ticket import TicketUpdate
from app.services.ticket_service import TicketService   

@pytest.mark.asyncio
async def test_update_ticket_title_success(mock_db):

    # Arrange
    service = TicketService(mock_db)

    existing_ticket = AsyncMock()
    existing_ticket.id = 1
    existing_ticket.title = "Login"
    existing_ticket.priority = "high"
    existing_ticket.status = "open"

    update_request = TicketUpdate(
        title="Updated"
    )

    updated_ticket = AsyncMock()
    updated_ticket.id = 1
    updated_ticket.title = "Updated"
    updated_ticket.priority = "high"
    updated_ticket.status = "open"

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=existing_ticket
    )

    service.repository.update_ticket = AsyncMock(
        return_value=updated_ticket
    )

    # Act
    result = await service.update_ticket(
        1,
        update_request
    )

    # Assert
    assert result.title == "Updated"

    service.repository.get_ticket_by_id.assert_called_once_with(1)

    service.repository.update_ticket.assert_called_once_with(
        existing_ticket,
        update_request
    )

@pytest.mark.asyncio
async def test_update_ticket_priority_success(mock_db):

    service = TicketService(mock_db)

    existing_ticket = AsyncMock()
    existing_ticket.status = "open"

    update_request = TicketUpdate(
        priority="medium"
    )

    updated_ticket = AsyncMock()
    updated_ticket.priority = "medium"

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=existing_ticket
    )

    service.repository.update_ticket = AsyncMock(
        return_value=updated_ticket
    )

    result = await service.update_ticket(
        1,
        update_request
    )

    assert result.priority == "medium"


@pytest.mark.asyncio
async def test_assign_ticket_success(mock_db):

    service = TicketService(mock_db)

    existing_ticket = AsyncMock()
    existing_ticket.status = "open"

    update_request = TicketUpdate(
        assignee="Haresh"
    )

    updated_ticket = AsyncMock()
    updated_ticket.assignee = "Haresh"

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=existing_ticket
    )

    service.repository.update_ticket = AsyncMock(
        return_value=updated_ticket
    )

    result = await service.update_ticket(
        1,
        update_request
    )

    assert result.assignee == "Haresh"


@pytest.mark.asyncio
async def test_update_multiple_fields(mock_db):

    service = TicketService(mock_db)

    existing_ticket = AsyncMock()
    existing_ticket.status = "open"

    update_request = TicketUpdate(
        title="Updated",
        priority="low",
        assignee="John"
    )

    updated_ticket = AsyncMock()
    updated_ticket.title = "Updated"
    updated_ticket.priority = "low"
    updated_ticket.assignee = "John"

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=existing_ticket
    )

    service.repository.update_ticket = AsyncMock(
        return_value=updated_ticket
    )

    result = await service.update_ticket(
        1,
        update_request
    )

    assert result.title == "Updated"
    assert result.priority == "low"
    assert result.assignee == "John"


@pytest.mark.asyncio
async def test_update_without_any_fields(mock_db):

    service = TicketService(mock_db)

    existing_ticket = AsyncMock()
    existing_ticket.status = "open"

    update_request = TicketUpdate()

    updated_ticket = AsyncMock()

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=existing_ticket
    )

    service.repository.update_ticket = AsyncMock(
        return_value=updated_ticket
    )

    await service.update_ticket(
        1,
        update_request
    )

    service.repository.update_ticket.assert_called_once()

@pytest.mark.asyncio
async def test_update_ticket_not_found(mock_db):

    service = TicketService(mock_db)

    update_request = TicketUpdate(
        title="Updated"
    )

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=None
    )

    with pytest.raises(TicketNotFoundError):

        await service.update_ticket(
            100,
            update_request
        )

@pytest.mark.asyncio
async def test_reopen_closed_ticket(mock_db):

    service = TicketService(mock_db)

    existing_ticket = AsyncMock()
    existing_ticket.status = "closed"

    update_request = TicketUpdate(
        status="open"
    )

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=existing_ticket
    )

    with pytest.raises(TicketClosedError):

        await service.update_ticket(
            1,
            update_request
        )

@pytest.mark.asyncio
async def test_update_repository_exception(mock_db):

    service = TicketService(mock_db)

    existing_ticket = AsyncMock()
    existing_ticket.status = "open"

    update_request = TicketUpdate(
        title="Updated"
    )

    service.repository.get_ticket_by_id = AsyncMock(
        return_value=existing_ticket
    )

    service.repository.update_ticket = AsyncMock(
        side_effect=Exception("Database Error")
    )

    with pytest.raises(Exception):

        await service.update_ticket(
            1,
            update_request
        )