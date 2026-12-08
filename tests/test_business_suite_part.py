import pathlib
import unittest

PART = pathlib.Path(__file__).resolve().parent.parent / "MARKETING/research/_parts/business_suite.md"


class BusinessSuitePartTest(unittest.TestCase):
    def setUp(self):
        self.text = PART.read_text(encoding="utf-8")
        self.lines = self.text.splitlines()

    def test_verifikation_offen_note_present(self):
        self.assertIn("Verifikation offen", self.text)

    def test_no_list_dash_lines(self):
        for line in self.lines:
            self.assertFalse(line.lstrip().startswith("- "), line)

    def test_no_dash_punctuation(self):
        for line in self.lines:
            if line.startswith("|---"):
                continue
            self.assertNotIn("—", line)
            self.assertNotIn("–", line)
            self.assertNotIn(" - ", line)

    def test_b_rows_stay_unverified_and_empty(self):
        rows = [l for l in self.lines if l.startswith("| B")]
        self.assertEqual(len(rows), 8)
        for row in rows:
            cells = [c.strip() for c in row.strip("|").split("|")]
            self.assertEqual(cells[2], "nicht verifiziert", row)
            self.assertEqual(cells[3:], ["", "", ""], row)

    def test_handoff_names_pages(self):
        self.assertIn("1170295510042639", self.text)
        self.assertIn("609176706604372", self.text)
        self.assertIn("Instagram Beiträgen", self.text)


if __name__ == "__main__":
    unittest.main()
