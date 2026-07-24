from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketUpdate


class TicketRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_ticket(
        self,
        ticket: TicketCreate,
    ) -> Ticket:
        new_ticket = Ticket(
            title=ticket.title,
            priority=ticket.priority,
        )

        self.db.add(new_ticket)
        await self.db.flush()
        await self.db.refresh(new_ticket)

        return new_ticket

    async def get_all_tickets(
        self,
    ) -> list[Ticket]:
        result = await self.db.execute(
            select(Ticket)
        )

        return result.scalars().all()

    async def get_ticket_by_id(
        self,
        ticket_id: int,
    ) -> Ticket | None:
        result = await self.db.execute(
            select(Ticket).where(
                Ticket.id == ticket_id
            )
        )

        return result.scalar_one_or_none()

    async def update_ticket(
        self,
        ticket: Ticket,
        ticket_data: TicketUpdate,
    ) -> Ticket:
        update_data = ticket_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(ticket, field, value)

        await self.db.flush()
        await self.db.refresh(ticket)

        return ticket

    async def delete_ticket(
        self,
        ticket: Ticket,
    ) -> None:
        await self.db.delete(ticket)
        await self.db.flush()