import unittest
from datetime import date, time

from civic_agenda.parser import load_meeting


class ParserTests(unittest.TestCase):
    def test_load_meeting_parses_sample_agenda(self):
        notice = load_meeting("data/sample_agenda.json")

        self.assertEqual(notice.city, "Riverton")
        self.assertEqual(notice.body, "City Council")
        self.assertEqual(notice.meeting_date, date(2026, 5, 14))
        self.assertEqual(notice.start_time, time(18, 30))
        self.assertEqual(len(notice.items), 5)
        self.assertEqual(notice.items[0].item_id, "A-101")


if __name__ == "__main__":
    unittest.main()
