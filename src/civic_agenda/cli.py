"""Command line interface for Civic Agenda Brief."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from civic_agenda.analysis import build_brief, topic_counts, validate_notice
from civic_agenda.parser import AgendaParseError, load_meeting


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        notice = load_meeting(args.agenda)
    except AgendaParseError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.command == "brief":
        brief = build_brief(notice, max_items=args.max_items)
        if args.output:
            args.output.write_text(brief, encoding="utf-8")
            print(f"Wrote {args.output}")
        else:
            print(brief, end="")
        return 0

    if args.command == "validate":
        errors = validate_notice(notice)
        if errors:
            for error in errors:
                print(f"- {error}")
            return 1
        print("OK")
        return 0

    if args.command == "topics":
        for topic, count in topic_counts(notice).items():
            print(f"{topic}\t{count}")
        return 0

    parser.error(f"Unknown command: {args.command}")
    return 2


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="civic-agenda",
        description="Generate public-facing briefs from municipal agenda JSON.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    brief = subparsers.add_parser("brief", help="Render a markdown agenda brief.")
    brief.add_argument("agenda", type=Path, help="Path to agenda JSON.")
    brief.add_argument("--max-items", type=int, default=5, help="High-attention items to include.")
    brief.add_argument("--output", type=Path, help="Optional path for markdown output.")

    validate = subparsers.add_parser("validate", help="Check public notice completeness.")
    validate.add_argument("agenda", type=Path, help="Path to agenda JSON.")

    topics = subparsers.add_parser("topics", help="Print agenda item counts by topic.")
    topics.add_argument("agenda", type=Path, help="Path to agenda JSON.")

    return parser


if __name__ == "__main__":
    raise SystemExit(main())
