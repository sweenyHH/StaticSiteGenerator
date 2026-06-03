import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq2(self):
        node = TextNode("This is a text node2", TextType.ITALIC)
        node2 = TextNode("This is a text node2", TextType.ITALIC)
        self.assertEqual(node, node2)

    def test_eq3(self):
        node = TextNode("This is a text node3", TextType.ITALIC, "https://www.google.com")
        node2 = TextNode("This is a text node3", TextType.ITALIC, "https://www.google.com")
        self.assertEqual(node, node2)

    def test_eq4(self):
        node = TextNode("This is a text node4", TextType.ITALIC, None)
        node2 = TextNode("This is a text node4", TextType.ITALIC, None)
        self.assertEqual(node, node2)


    def test_noteq1(self):
        node = TextNode("This is a text node1", TextType.BOLD, None)
        node2 = TextNode("This is a text node1", TextType.ITALIC, None)
        self.assertNotEqual(node, node2)

    def test_noteq2(self):
        node = TextNode("This is a text node2", TextType.ITALIC, None)
        node2 = TextNode("This is a different text node2", TextType.ITALIC, None)
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.PLAIN)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")



    def test_bold(self):
        node = TextNode("Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold text")



    def test_italic(self):
        node = TextNode("Italic text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic text")


    def test_code(self):
        node = TextNode("print('Hi')", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('Hi')")


    def test_link(self):
        node = TextNode("Click me", TextType.LINKS, "https://example.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Click me")
        self.assertEqual(html_node.props["href"], "https://example.com")


    def test_image(self):
        node = TextNode("An image", TextType.IMAGES, "https://img.com/pic.png")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props["src"], "https://img.com/pic.png")
        self.assertEqual(html_node.props["alt"], "An image")


    def test_invalid_type(self):
        node = TextNode("Oops", "not_a_type")
        with self.assertRaises(Exception):
            text_node_to_html_node(node)


    def test_link_missing_url(self):
        node = TextNode("Click me", TextType.LINKS)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.props["href"], None)







if __name__ == "__main__":
    unittest.main()