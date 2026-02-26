from htmlnode import LeafNode, ParentNode


def test_to_html_with_children(self):
    child_node = LeafNode("span", "child")
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(
        parent_node.to_html(),
        "<div><span>child</span></div>"
    )


def test_to_html_with_grandchildren(self):
    grandchild_node = LeafNode("b", "grandchild")
    child_node = ParentNode("span", [grandchild_node])
    parent_node = ParentNode("div", [child_node])
    self.assertEqual(
        parent_node.to_html(),
        "<div><span><b>grandchild</b></span></div>",
    )


def test_parent_multiple_children(self):
    node = ParentNode(
        "p",
        [
            LeafNode("b", "Bold"),
            LeafNode(None, "Normal"),
            LeafNode("i", "Italic"),
        ],
    )
    self.assertEqual(
        node.to_html(),
        "<p><b>Bold</b>Normal<i>Italic</i></p>"
    )


def test_parent_no_tag(self):
    with self.assertRaises(ValueError):
        ParentNode(None, [LeafNode("b", "text")]).to_html()


def test_parent_no_children(self):
    with self.assertRaises(ValueError):
        ParentNode("div", None).to_html()


def test_parent_with_props(self):
    node = ParentNode(
        "div",
        [LeafNode("span", "text")],
        {"class": "container"},
    )
    self.assertEqual(
        node.to_html(),
        '<div class="container"><span>text</span></div>'
    )

