from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from uuid import UUID
from app.core.database import Base


class Ticket(Base):
    __tablename__ = "tickets"
    id: Mapped[int] = mapped_column(primary_key=True,index=True,)
    title: Mapped[str] = mapped_column(String(255),nullable=False,)
    priority: Mapped[str] = mapped_column(String(50),nullable=False,)
    status: Mapped[str] = mapped_column(String(50),default="open",)
    assignee: Mapped[str | None] = mapped_column(String(255),nullable=True,)
    assignee_email: Mapped[str | None] = mapped_column(String(254),nullable=True,)