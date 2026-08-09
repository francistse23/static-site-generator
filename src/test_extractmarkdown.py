import unittest
from extractmarkdown import extract_markdown_images, extract_markdown_links


class TestExtractMarkdownImages(unittest.TestCase):
    def test_single_image(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif)"
        self.assertListEqual(
            [("rick roll", "https://i.imgur.com/aKaOqIh.gif")],
            extract_markdown_images(text),
        )

    def test_multiple_images(self):
        text = (
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) "
            "and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        self.assertListEqual(
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            extract_markdown_images(text),
        )

    def test_no_images(self):
        text = "This is plain text with no images at all."
        self.assertListEqual([], extract_markdown_images(text))

    def test_image_with_empty_alt_text(self):
        text = "An image with no alt: ![](https://i.imgur.com/blank.png)"
        self.assertListEqual(
            [("", "https://i.imgur.com/blank.png")],
            extract_markdown_images(text),
        )

    def test_does_not_match_links(self):
        # regular links should NOT be picked up by the image extractor
        text = "This is a [link](https://www.boot.dev), not an image."
        self.assertListEqual([], extract_markdown_images(text))

    def test_image_and_link_mixed(self):
        text = (
            "Here is a ![screenshot](https://i.imgur.com/abc.png) "
            "and a [link](https://www.boot.dev) in the same string."
        )
        self.assertListEqual(
            [("screenshot", "https://i.imgur.com/abc.png")],
            extract_markdown_images(text),
        )


class TestExtractMarkdownLinks(unittest.TestCase):
    def test_single_link(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev)"
        self.assertListEqual(
            [("to boot dev", "https://www.boot.dev")],
            extract_markdown_links(text),
        )

    def test_multiple_links(self):
        text = (
            "This is text with a link [to boot dev](https://www.boot.dev) "
            "and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
            extract_markdown_links(text),
        )

    def test_no_links(self):
        text = "This is plain text with no links at all."
        self.assertListEqual([], extract_markdown_links(text))

    def test_link_with_empty_anchor_text(self):
        text = "A link with no text: [](https://www.boot.dev)"
        self.assertListEqual(
            [("", "https://www.boot.dev")],
            extract_markdown_links(text),
        )

    def test_does_not_match_images(self):
        # images should NOT be picked up by the link extractor
        text = "Here is an image ![alt text](https://i.imgur.com/abc.png)"
        self.assertListEqual([], extract_markdown_links(text))

    def test_image_and_link_mixed(self):
        text = (
            "Here is a ![screenshot](https://i.imgur.com/abc.png) "
            "and a [link](https://www.boot.dev) in the same string."
        )
        self.assertListEqual(
            [("link", "https://www.boot.dev")],
            extract_markdown_links(text),
        )


if __name__ == "__main__":
    unittest.main()
