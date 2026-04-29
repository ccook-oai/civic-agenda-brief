"""Domain models for municipal meeting notices."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, time


@dataclass(frozen=True)
class AgendaItem:
    """A single item on a public meeting agenda."""

    item_id: str
    title: str
    department: str
    topic: str
    summary: str
    public_hearing: bool = False
    consent_item: bool = False
    estimated_cost: float | None = None
    equity_note: str | None = None
    source_url: str | None = None


@dataclass(frozen=True)
class MeetingNotice:
    """A city meeting notice plus its agenda items."""

    city: str
    body: str
    meeting_date: date
    start_time: time
    location: str
    remote_url: str | None
    items: tuple[AgendaItem, ...]

    @property
    def display_name(self) -> str:
        return f"{self.city} {self.body}"
