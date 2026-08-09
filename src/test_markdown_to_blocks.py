import unittest

from markdown_to_blocks import markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
            This is **bolded** paragraph

            This is another paragraph with _italic_ text and `code` here
            This is the same paragraph on a new line

            - This is a list
            - with items
            """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_single_block(self):
        md = "Just one paragraph with no blank lines."
        self.assertEqual(
            markdown_to_blocks(md),
            ["Just one paragraph with no blank lines."],
        )

    def test_empty_string(self):
        self.assertEqual(markdown_to_blocks(""), [])

    def test_whitespace_only(self):
        self.assertEqual(markdown_to_blocks("   \n\n   \n\n\t"), [])

    def test_leading_and_trailing_blank_lines(self):
        md = "\n\n\nHello world\n\n\n"
        self.assertEqual(markdown_to_blocks(md), ["Hello world"])

    def test_multiple_blank_lines_between_blocks(self):
        md = "First block\n\n\n\nSecond block"
        self.assertEqual(
            markdown_to_blocks(md),
            ["First block", "Second block"],
        )

    def test_strips_per_line_indentation(self):
        md = "    indented line one\n    indented line two"
        self.assertEqual(
            markdown_to_blocks(md),
            ["indented line one\nindented line two"],
        )

    def test_heading_and_paragraph(self):
        md = "# Heading\n\nA paragraph below the heading."
        self.assertEqual(
            markdown_to_blocks(md),
            ["# Heading", "A paragraph below the heading."],
        )

    def test_preserves_internal_single_newlines(self):
        md = "line one\nline two\nline three"
        self.assertEqual(
            markdown_to_blocks(md),
            ["line one\nline two\nline three"],
        )

    def test_ordered_list_block(self):
        md = "1. first\n2. second\n3. third"
        self.assertEqual(
            markdown_to_blocks(md),
            ["1. first\n2. second\n3. third"],
        )


if __name__ == "__main__":
    unittest.main()
