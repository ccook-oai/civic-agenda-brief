"""Load municipal agenda JSON into typed meeting models."""

from __future__ import annotations

import json
from datetime import date, time
from pathlib import Path
from typing import Any

from civic_agenda.models import AgendaItem, MeetingNotice


class AgendaParseError(ValueError):
    """Raised when an agenda file cannot be parsed into a meeting notice."""


def load_meeting(path: str | Path) -> MeetingNotice:
    """Load a meeting notice from a JSON file."""

    agenda_path = Path(path)
    try:
        payload = json.loads(agenda_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AgendaParseError(f"{agenda_path} is not valid JSON: {exc}") from exc
    except OSError as exc:
        raise AgendaParseError(f"Could not read {agenda_path}: {exc}") from exc

    if not isinstance(payload, dict):
        raise AgendaParseError("Agenda payload must be a JSON object.")

    try:
        items = tuple(_parse_item(item) for item in payload["items"])
        return MeetingNotice(
            city=str(payload["city"]),
            body=str(payload["body"]),
            meeting_date=date.fromisoformat(str(payload["meeting_date"])),
            start_time=time.fromisoformat(str(payload["start_time"])),
            location=str(payload["location"]),
            remote_url=_optional_str(payload.get("remote_url")),
            items=items,
        )
    except KeyError as exc:
        raise AgendaParseError(f"Missing required field: {exc.args[0]}") from exc
    except (TypeError, ValueError) as exc:
        raise AgendaParseError(f"Invalid agenda payload: {exc}") from exc


def _parse_item(payload: Any) -> AgendaItem:
    if not isinstance(payload, dict):
        raise AgendaParseError("Each agenda item must be a JSON object.")

    return AgendaItem(
        item_id=str(payload["id"]),
        title=str(payload["title"]),
        department=str(payload["department"]),
        topic=str(payload["topic"]),
        summary=str(payload["summary"]),
        public_hearing=bool(payload.get("public_hearing", False)),
        consent_item=bool(payload.get("consent_item", False)),
        estimated_cost=_optional_float(payload.get("estimated_cost")),
        equity_note=_optional_str(payload.get("equity_note")),
        source_url=_optional_str(payload.get("source_url")),
    )


def _optional_float(value: Any) -> float | None:
    if value in (None, ""):
        return None
    return float(value)


def _optional_str(value: Any) -> str | None:
    if value in (None, ""):
        return None
    return str(value)
