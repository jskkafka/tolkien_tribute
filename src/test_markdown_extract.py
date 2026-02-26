import unittest
from markdown_extract import (
    extract_markdown_images,
    extract_markdown_links,
)


class TestMarkdownExtraction(unittest.TestCase):

    def test_extract_markdown_images_single(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches,
        )

    def test_extract_markdown_images_multiple(self):
        text = (
            "![rick](https://a.com) and "
            "![obi](https://b.com)"
        )
        matches = extract_markdown_images(text)
        self.assertListEqual(
            [("rick", "https://a.com"), ("obi", "https://b.com")],
            matches,
        )

    def test_extract_markdown_links_single(self):
        matches = extract_markdown_links(
            "A link to [boot dev](https://www.boot.dev)"
        )
        self.assertListEqual(
            [("boot dev", "https://www.boot.dev")],
            matches,
        )

    def test_extract_markdown_links_multiple(self):
        text = (
            "Go to [boot](https://boot.dev) "
            "and [youtube](https://youtube.com)"
        )
        matches = extract_markdown_links(text)
        self.assertListEqual(
            [
                ("boot", "https://boot.dev"),
                ("youtube", "https://youtube.com"),
            ],
            matches,
        )

    def test_images_not_counted_as_links(self):
        text = "![img](https://a.com)"
        matches = extract_markdown_links(text)
        self.assertListEqual([], matches)


if __name__ == "__main__":
    unittest.main()

