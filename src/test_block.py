import unittest

from block import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_heading_levels(self):
        for hashes in range(1, 7):
            block = "#" * hashes + " Heading text"
            self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_heading_requires_space(self):
        self.assertEqual(block_to_block_type("#NoSpace"), BlockType.PARAGRAPH)

    def test_heading_too_many_hashes(self):
        self.assertEqual(block_to_block_type("####### Too many"), BlockType.PARAGRAPH)

    def test_code_block(self):
        block = "```\nprint('hello')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_block_empty(self):
        self.assertEqual(block_to_block_type("```\n```"), BlockType.CODE)

    def test_code_block_missing_leading_newline(self):
        self.assertEqual(block_to_block_type("```code```"), BlockType.PARAGRAPH)

    def test_quote_block(self):
        block = "> first line\n> second line"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_block_no_space(self):
        block = ">no space\n>still a quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_block_one_line_missing_marker(self):
        block = "> a quote\nnot a quote"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_unordered_list(self):
        block = "- item one\n- item two\n- item three"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_unordered_list_requires_space(self):
        block = "-item without space"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list(self):
        block = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_ordered_list_wrong_start(self):
        block = "2. first\n3. second"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_non_incrementing(self):
        block = "1. first\n3. second"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_requires_space(self):
        block = "1.first"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_paragraph(self):
        block = "Just some normal text\nspanning two lines."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_single_line_paragraph(self):
        self.assertEqual(block_to_block_type("plain text"), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
