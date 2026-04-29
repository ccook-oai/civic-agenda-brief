import unittest
from datetime import date, time

from civic_agenda.analysis import build_brief, topic_counts, validate_notice
from civic_agenda.models import AgendaItem, MeetingNotice
from civic_agenda.parser import load_meeting


class AnalysisTests(unittest.TestCase):
    def test_topic_counts_normalizes_topics(self):
        notice = load_meeting("data/sample_agenda.json")

        self.assertEqual(
            topic_counts(notice),
            {
                "climate": 1,
                "housing": 1,
                "procurement": 1,
                "public safety": 1,
                "transportation": 1,
            },
        )

    def test_build_brief_highlights_public_hearings_and_large_spend(self):
        notice = load_meeting("data/sample_agenda.json")

        brief = build_brief(notice, max_items=2)

        self.assertIn("# Riverton City Council Agenda Brief", brief)
        self.assertIn(
            "A-101: Public hearing on downtown affordable housing overlay",
            brief,
        )
        self.assertIn("B-204: Authorize safe routes to school construction contract", brief)
        self.assertIn("$1,850,000", brief)

    def test_validate_notice_reports_missing_remote_url_for_hybrid_access(self):
        notice = MeetingNotice(
            city="Riverton",
            body="Planning Commission",
            meeting_date=date(2026, 5, 20),
            start_time=time(19, 0),
            location="City Hall",
            remote_url=None,
            items=(
                AgendaItem(
                    item_id="P-1",
                    title="Zoning text amendment",
                    department="Planning",
                    topic="housing",
                    summary="Consider a minor text amendment.",
                ),
            ),
        )

        self.assertIn(
            "Hybrid meeting notices should include a remote_url.",
            validate_notice(notice),
        )

    def test_validate_notice_reports_duplicate_agenda_item_ids(self):
        notice = MeetingNotice(
            city="Riverton",
            body="City Council",
            meeting_date=date(2026, 5, 20),
            start_time=time(19, 0),
            location="City Hall",
            remote_url="https://riverton.example.gov/meetings/2026-05-20",
            items=(
                AgendaItem(
                    item_id="A-101",
                    title="First item",
                    department="Planning",
                    topic="housing",
                    summary="First item summary.",
                ),
                AgendaItem(
                    item_id="A-101",
                    title="Second item",
                    department="Public Works",
                    topic="transportation",
                    summary="Second item summary.",
                ),
            ),
        )

        self.assertIn("Duplicate agenda item id: A-101.", validate_notice(notice))


if __name__ == "__main__":
    unittest.main()
