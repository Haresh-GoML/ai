from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_db
from app.exceptions.ticket import (
    TicketClosedError,
    TicketNotFoundError,
)
from app.schemas.ticket import (
    TicketCreate,
    TicketResponse,
    TicketUpdate,
)
from app.services.ticket_service import TicketService

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"],
)


@router.post(
    "/",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_ticket(
    ticket: TicketCreate,
    db: AsyncSession = Depends(get_db),
):
    return await TicketService(db).create_ticket(ticket)


@router.get(
    "/",
    response_model=list[TicketResponse],
)
async def get_all_tickets(
    db: AsyncSession = Depends(get_db),
):
    return await TicketService(db).get_all_ticket()


@router.get(
    "/{ticket_id}",
    response_model=TicketResponse,
)
async def get_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = TicketService(db)

    try:
        return await service.get_ticket(ticket_id)

    except TicketNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )


@router.put(
    "/{ticket_id}",
    response_model=TicketResponse,
)
async def update_ticket(
    ticket_id: int,
    ticket: TicketUpdate,
    db: AsyncSession = Depends(get_db),
):
    service = TicketService(db)

    try:
        return await service.update_ticket(
            ticket_id,
            ticket,
        )

    except TicketNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )

    except TicketClosedError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Closed tickets cannot be reopened",
        )


@router.delete(
    "/{ticket_id}",
    status_code=status.HTTP_200_OK,
)
async def delete_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
):
    service = TicketService(db)

    try:
        await service.delete_ticket(ticket_id)

        return {
            "message": "Ticket deleted successfully",
        }

    except TicketNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )