import unittest
from focus_forge import format_duration


class DurationTests(unittest.TestCase):
    def test_formats_minutes_and_seconds(self) -> None:
        self.assertEqual(format_duration(0), "00:00")
        self.assertEqual(format_duration(65), "01:05")


if __name__ == "__main__":
    unittest.main()
