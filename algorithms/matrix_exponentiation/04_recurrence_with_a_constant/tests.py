import sys
import unittest
from pathlib import Path


if __package__:
    from .recurrence_with_a_constant import job_count
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from recurrence_with_a_constant import job_count


class TestJobCount(unittest.TestCase):
    def test_first_rounds(self) -> None:
        for n, expected in enumerate([1, 5, 13, 29, 61, 125, 253]):
            with self.subTest(n=n):
                self.assertEqual(job_count(n), expected)

    def test_against_closed_form(self) -> None:
        # Adding three to both sides shows that (jobs + 3) doubles each round.
        for n in (0, 1, 4, 10, 20, 63, 100, 1000):
            with self.subTest(n=n):
                self.assertEqual(job_count(n), 4 * 2 ** n - 3)

    def test_invalid_round(self) -> None:
        self.assertRaises(ValueError, job_count, -1)
        self.assertRaises(TypeError, job_count, "3")


if __name__ == "__main__":
    unittest.main(verbosity=2)
