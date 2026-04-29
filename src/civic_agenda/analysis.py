"""Analyze agenda items and render public-facing briefs."""

from __future__ import annotations

from collections import Counter

from civic_agenda.models import AgendaItem, MeetingNotice

HIGH_INTEREST_TOPICS = {
    "housing",
    "public safety",
    "transportation",
    "budget",
    "climate",
}


def validate_notice(notice: MeetingNotice) -> list[str]:
    """Return validation messages for public notice completeness."""

    errors: list[str] = []
    if not notice.city.strip():
        errors.append("Meeting city is required.")
    if not notice.body.strip():
        errors.append("Meeting body is required.")
    if not notice.location.strip():
        errors.append("Meeting location is required.")
    if not notice.remote_url:
        errors.append("Hybrid meeting notices should include a remote_url.")
    if not notice.items:
        errors.append("At least one agenda item is required.")

    for item in notice.items:
        label = item.item_id or "<missing id>"
        if not item.item_id.strip():
            errors.append("Agenda item id is required.")
        if not item.title.strip():
            errors.append(f"Agenda item {label} is missing a title.")
        if not item.department.strip():
            errors.append(f"Agenda item {label} is missing a department.")
        if not item.summary.strip():
            errors.append(f"Agenda item {label} is missing a summary.")
        if item.public_hearing and not item.source_url:
            errors.append(f"Public hearing item {label} should include a source_url.")

    return errors


def topic_counts(notice: MeetingNotice) -> dict[str, int]:
    """Return agenda item counts by normalized topic."""

    counts = Counter(item.topic.strip().lower() for item in notice.items)
    return dict(sorted(counts.items()))


def build_brief(notice: MeetingNotice, max_items: int = 5) -> str:
    """Render a concise markdown agenda brief."""

    topics = topic_counts(notice)
    ranked_items = sorted(
        notice.items,
        key=lambda item: (_interest_score(item), item.estimated_cost or 0),
        reverse=True,
    )
    highlighted = ranked_items[:max_items]

    lines = [
        f"# {notice.display_name} Agenda Brief",
        "",
        f"**Meeting:** {notice.meeting_date.isoformat()} at {notice.start_time.strftime('%H:%M')}",
        f"**Location:** {notice.location}",
    ]

    if notice.remote_url:
        lines.append(f"**Remote access:** {notice.remote_url}")

    lines.extend(
        [
            "",
            "## Snapshot",
            "",
            f"- {len(notice.items)} agenda items across {len(topics)} topics.",
            f"- {sum(1 for item in notice.items if item.public_hearing)} public hearing item(s).",
            f"- {sum(1 for item in notice.items if item.consent_item)} consent calendar item(s).",
            "",
            "## Topic Mix",
            "",
        ]
    )

    for topic, count in topics.items():
        lines.append(f"- {topic.title()}: {count}")

    lines.extend(["", "## High-Attention Items", ""])
    for item in highlighted:
        markers = _item_markers(item)
        marker_text = f" ({', '.join(markers)})" if markers else ""
        lines.append(f"### {item.item_id}: {item.title}{marker_text}")
        lines.append(f"- Department: {item.department}")
        lines.append(f"- Topic: {item.topic.title()}")
        if item.estimated_cost is not None:
            lines.append(f"- Estimated cost: {_format_money(item.estimated_cost)}")
        if item.equity_note:
            lines.append(f"- Equity note: {item.equity_note}")
        lines.append(f"- Summary: {item.summary}")
        if item.source_url:
            lines.append(f"- Source: {item.source_url}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def _interest_score(item: AgendaItem) -> int:
    score = 0
    if item.public_hearing:
        score += 4
    if item.topic.strip().lower() in HIGH_INTEREST_TOPICS:
        score += 2
    if item.estimated_cost and item.estimated_cost >= 250_000:
        score += 2
    if item.equity_note:
        score += 1
    if item.consent_item:
        score -= 1
    return score


def _item_markers(item: AgendaItem) -> list[str]:
    markers: list[str] = []
    if item.public_hearing:
        markers.append("public hearing")
    if item.consent_item:
        markers.append("consent")
    if item.estimated_cost and item.estimated_cost >= 250_000:
        markers.append("large spend")
    return markers


def _format_money(value: float) -> str:
    return f"${value:,.0f}"
