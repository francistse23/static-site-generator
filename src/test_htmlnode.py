import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_eq(self):
        node = HTMLNode(
            "h1",
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            },
        )
        self.assertEqual(
            node.props_to_html(), ' href="https://www.google.com" target="_blank"'
        )

    def test_raise_not_impl_(self):
        node = HTMLNode(
            "h1",
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            },
        )
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_tag_eq(self):
        node = HTMLNode("div")
        self.assertEqual(node.tag, "div")


if __name__ == "__main__":
    unittest.main()
