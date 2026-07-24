from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    computed_field,
    field_validator,
    Field,
)

class TicketCreate(BaseModel):
    title: str = Field(
        min_length=3,
        max_length=200,
    )
    priority: Literal["low", "medium", "high"]


class TicketUpdate(BaseModel):
    title: str | None = None
    priority: Literal["low", "medium", "high"] | None = None
    status: Literal["open", "inprogress", "resolved", "closed"] | None = None
    assignee: str | None = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, value):

        if value is None:
            return value

        value = value.strip()

        if value == "":
            raise ValueError("Title cannot be blank")

        return value

class TicketResponse(BaseModel):
    id: int
    title: str
    priority: Literal["low", "medium", "high"]
    status: Literal["open", "inprogress", "resolved", "closed"]
    assignee: str | None = None

    @computed_field
    @property
    def is_resolved(self) -> bool:
        return self.status == "resolved"

    model_config = ConfigDict(from_attributes=True)


class SummarizeRequest(BaseModel):
    ticket_description: str


class SummarizeResponse(BaseModel):
    summary: str
    suggested_response: str