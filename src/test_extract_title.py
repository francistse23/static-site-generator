import unittest

from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_strips_whitespace(self):
        self.assertEqual(extract_title("#    Padded title   "), "Padded title")

    def test_finds_title_among_other_lines(self):
        md = "Some intro\n\n# The Title\n\nMore text"
        self.assertEqual(extract_title(md), "The Title")

    def test_ignores_deeper_headings(self):
        md = "## Not this\n\n# Yes this"
        self.assertEqual(extract_title(md), "Yes this")

    def test_raises_when_no_h1(self):
        with self.assertRaises(ValueError):
            extract_title("## Only an h2\n\nParagraph text")

    def test_raises_on_empty(self):
        with self.assertRaises(ValueError):
            extract_title("")

    def test_first_h1_wins(self):
        md = "# First\n\n# Second"
        self.assertEqual(extract_title(md), "First")


if __name__ == "__main__":
    unittest.main()
