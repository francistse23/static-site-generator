import unittest

from markdown_to_html_node import markdown_to_html_node


class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = "# Heading one\n\n### Heading _three_"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><h1>Heading one</h1><h3>Heading <i>three</i></h3></div>",
        )

    def test_quote(self):
        md = "> This is a quote\n> spanning **two** lines"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>This is a quote spanning <b>two</b> lines</blockquote></div>",
        )

    def test_unordered_list(self):
        md = "- item one\n- item two with `code`\n- item three"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ul><li>item one</li><li>item two with <code>code</code></li><li>item three</li></ul></div>",
        )

    def test_ordered_list(self):
        md = "1. first\n2. second with _italic_\n3. third"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ol><li>first</li><li>second with <i>italic</i></li><li>third</li></ol></div>",
        )

    def test_mixed_document(self):
        md = """
# Title

A paragraph with a [link](https://example.com).

- one
- two
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            '<div><h1>Title</h1><p>A paragraph with a <a href="https://example.com">link</a>.</p><ul><li>one</li><li>two</li></ul></div>',
        )

    def test_image_and_link(self):
        md = "![alt text](https://img.example/x.png) and [a link](https://example.com)"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            '<div><p><img src="https://img.example/x.png" alt="alt text"></img> and <a href="https://example.com">a link</a></p></div>',
        )

    def test_full_document_matches_reference(self):
        md = "# Header\n\nParagraph\n\n- List item\n- List item\n\n[link](somewhere)\n\n![image](something)\n\n_italics_\n\n**bold**"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            '<div><h1>Header</h1><p>Paragraph</p><ul><li>List item</li><li>List item</li></ul>'
            '<p><a href="somewhere">link</a></p><p><img src="something" alt="image"></img></p>'
            "<p><i>italics</i></p><p><b>bold</b></p></div>",
        )

    def test_code_block_no_inline_parsing(self):
        md = "```\n- not a list\n**not bold**\n```"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><pre><code>- not a list\n**not bold**\n</code></pre></div>",
        )


if __name__ == "__main__":
    unittest.main()
