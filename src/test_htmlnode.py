import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode
from markdownparser import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_link, split_nodes_image, text_to_textnodes
from textnode import TextNode, TextType
from blockparser import markdown_to_blocks, block_to_block_type, BlockType

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode(
            "<p>",
            "some text",
            None,
            {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        node2 = HTMLNode(
            "<p>",
            "some text",
            None,
            {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        self.assertEqual(node.__repr__(), node2.__repr__())


    def test_noteq(self):
        node = HTMLNode(
            "<p>",
            "some text",
            None,
            {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        node2 = HTMLNode(
            "<p>",
            "some text",
            None,
            {
                "href": "https://www.9gag.com",
                "target": "_blank",
            }
        )
        self.assertNotEqual(node.__repr__(), node2.__repr__())


    def test_props_to_html(self):
        node = HTMLNode(
            "<p>",
            "some text",
            None,
            {
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        self.assertEqual(node.props_to_html(), " href=\"https://www.google.com\" target=\"_blank\"")


    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_title(self):
        node = LeafNode("title", "Simple Title")
        self.assertEqual(node.to_html(), "<title>Simple Title</title>")

    def test_leaf_to_html_b(self):
        node = LeafNode("b", "Hello, world!")
        self.assertEqual(node.to_html(), "<b>Hello, world!</b>")

    
# wanted to have a testcase for the ValueError... did not work... value error is visible but tests fails. Need to investigate how I can make a test pass if the expected error is raised.

    #def test_leaf_to_html_no_value(self):
    #    node = LeafNode("b", None)
    #    self.assertEqual(node.to_html(), "value is required for a leaf node")

    def test_leaf_to_html(self):
        node = LeafNode(None, "Hello, world!")
        node2 = LeafNode("p", None)
        self.assertEqual(node.to_html(), "Hello, world!")
        with self.assertRaises(ValueError) as no_value:
            node2.to_html()
        self.assertEqual(no_value.exception.__str__(), "value is required for a leaf node")


    def test_parent_node_to_html(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )

        self.assertEqual(node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")


    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )


    def test_split_code(self):
        node = TextNode("This is `code` text", TextType.PLAIN)
        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(len(result), 3)
        self.assertEqual(result[0], TextNode("This is ", TextType.PLAIN))
        self.assertEqual(result[1], TextNode("code", TextType.CODE))
        self.assertEqual(result[2], TextNode(" text", TextType.PLAIN))


    def test_multiple_code_blocks(self):
        node = TextNode("A `code` and another `block` here", TextType.PLAIN)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("A ", TextType.PLAIN),
            TextNode("code", TextType.CODE),
            TextNode(" and another ", TextType.PLAIN),
            TextNode("block", TextType.CODE),
            TextNode(" here", TextType.PLAIN),
        ])


    def test_no_delimiter(self):
        node = TextNode("Just normal text", TextType.PLAIN)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [node])

    
    def test_non_text_nodes_unchanged(self):
        node = TextNode("bold", TextType.BOLD)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [node])


    def test_mixed_nodes(self):
        nodes = [
            TextNode("Start ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" and `code`", TextType.PLAIN),
        ]

        result = split_nodes_delimiter(nodes, "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("Start ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.PLAIN),
            TextNode("code", TextType.CODE),
        ])

    
    def test_missing_closing_delimiter(self):
        node = TextNode("This is `broken text", TextType.PLAIN)

        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "`", TextType.CODE)



    def test_empty_segments(self):
        node = TextNode("`code`", TextType.PLAIN)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("code", TextType.CODE),
    ])



    def test_delimiter_edges(self):
        node = TextNode("`code` text", TextType.PLAIN)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("code", TextType.CODE),
            TextNode(" text", TextType.PLAIN),
        ])


    def test_bold_split(self):
        node = TextNode("This is **bold** text", TextType.PLAIN)

        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(result, [
            TextNode("This is ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.PLAIN),
        ])


    def test_code_inside_bold_like_text(self):
        node = TextNode("**bold with `code` inside**", TextType.PLAIN)

        result = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(result, [
            TextNode("**bold with ", TextType.PLAIN),
            TextNode("code", TextType.CODE),
            TextNode(" inside**", TextType.PLAIN),
        ])

      
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
       


    def test_split_links(self):
        node = TextNode(
            "Click [here](https://a.com) and [there](https://b.com)",
            TextType.PLAIN,
        )

        result = split_nodes_link([node])

        self.assertEqual(result, [
            TextNode("Click ", TextType.PLAIN),
            TextNode("here", TextType.LINKS, "https://a.com"),
            TextNode(" and ", TextType.PLAIN),
            TextNode("there", TextType.LINKS, "https://b.com"),
        ])

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.PLAIN),
                TextNode(
                    "second image", TextType.IMAGES, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )


    def test_link_edges(self):
        node = TextNode(
            "[start](https://start.com) middle [end](https://end.com)",
            TextType.PLAIN,
        )

        result = split_nodes_link([node])

        self.assertEqual(result, [
            TextNode("start", TextType.LINKS, "https://start.com"),
            TextNode(" middle ", TextType.PLAIN),
            TextNode("end", TextType.LINKS, "https://end.com"),
        ])



    def test_no_links(self):
        node = TextNode("Just plain text", TextType.PLAIN)

        result = split_nodes_link([node])

        self.assertEqual(result, [node])




    def test_mixed_nodes_links(self):
        nodes = [
            TextNode("Start ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" and [link](https://a.com)", TextType.PLAIN),
        ]

        result = split_nodes_link(nodes)

        self.assertEqual(result, [
            TextNode("Start ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.PLAIN),
            TextNode("link", TextType.LINKS, "https://a.com"),
        ])


    def test_text_to_textnodes(self):
        text = "This is **bold** and _italic_ and `code` and [link](https://a.com)"

        result = text_to_textnodes(text)

        self.assertEqual(result, [
            TextNode("This is ", TextType.PLAIN),
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.PLAIN),
            TextNode("italic", TextType.ITALIC),
            TextNode(" and ", TextType.PLAIN),
            TextNode("code", TextType.CODE),
            TextNode(" and ", TextType.PLAIN),
            TextNode("link", TextType.LINKS, "https://a.com"),
        ])







if __name__ == "__main__":
    unittest.main()