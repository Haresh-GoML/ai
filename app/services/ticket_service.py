from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions.ticket import (
    TicketClosedError,
    TicketNotFoundError,
)
from app.repo.ticket_repository import TicketRepository
from app.schemas.ticket import TicketCreate, TicketUpdate


class TicketService:

    def __init__(self, db: AsyncSession):
        self.repository = TicketRepository(db)

    async def create_ticket(
        self,
        ticket: TicketCreate,
    ):
        return await self.repository.create_ticket(ticket)

    async def get_all_ticket(self):
        return await self.repository.get_all_tickets()

    async def get_ticket(
        self,
        ticket_id: int,
    ):
        ticket = await self.repository.get_ticket_by_id(ticket_id)

        if ticket is None:
            raise TicketNotFoundError()

        return ticket

    async def update_ticket(
        self,
        ticket_id: int,
        ticket_data: TicketUpdate,
    ):
        ticket = await self.repository.get_ticket_by_id(ticket_id)

        if ticket is None:
            raise TicketNotFoundError()

        if (
            ticket.status == "closed"
            and ticket_data.status == "open"
        ):
            raise TicketClosedError()

        return await self.repository.update_ticket(
            ticket,
            ticket_data,
        )

    async def delete_ticket(
        self,
        ticket_id: int,
    ):
        ticket = await self.repository.get_ticket_by_id(ticket_id)

        if ticket is None:
            raise TicketNotFoundError()

        await self.repository.delete_ticket(ticket)

        return True