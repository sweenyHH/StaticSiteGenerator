import unittest
from contentgenerator import extract_title

class TestExtractTitle(unittest.TestCase):
    
    def test_valid_title(self):
        md = "# My Title\nSome content"
        self.assertEqual(extract_title(md), "My Title")

    def test_title_with_only_header(self):
        md = "# Hello"
        self.assertEqual(extract_title(md), "Hello")

    def test_title_in_second_line(self):
        md = "Intro text\n# Second Title\nMore text"
        self.assertEqual(extract_title(md), "Second Title")

    def test_no_title_raises_error(self):
        md = "No title here\nJust text"
        with self.assertRaises(ValueError):
            extract_title(md)

    def test_wrong_header_format(self):
        md = "## Not a valid title\nText"
        with self.assertRaises(ValueError):
            extract_title(md)
