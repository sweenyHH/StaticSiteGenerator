import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode
from markdownparser import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_link, split_nodes_image, text_to_textnodes
from blockparser import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node, BlockType

class TestHTMLNode(unittest.TestCase):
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


    def test_heading(self):
        block = "### This is a heading"
        assert block_to_block_type(block) == BlockType.HEADING


    def test_code_block(self):
        block = "```\nprint('hello')\n```"
        assert block_to_block_type(block) == BlockType.CODE



    def test_quote_block_valid(self):
        block = "> line one\n> line two"
        assert block_to_block_type(block) == BlockType.QUOTE


    def test_quote_block_invalid(self):
        block = "> line one\nnot quoted"
        assert block_to_block_type(block) == BlockType.PARAGRAPH


    def test_unordered_list(self):
        block = "- item one\n- item two\n- item three"
        assert block_to_block_type(block) == BlockType.UNORDERED_LIST


    def test_ordered_list_valid(self):
        block = "1. one\n2. two\n3. three"
        assert block_to_block_type(block) == BlockType.ORDERED_LIST


    def test_ordered_list_invalid_sequence(self):
        block = "1. one\n3. three\n4. four"
        assert block_to_block_type(block) == BlockType.PARAGRAPH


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


    def test_heading_with_inline(self):
        md = """
    # This is a **bold** heading with _italic_ text
    """

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><h1>This is a <b>bold</b> heading with <i>italic</i> text</h1></div>",
        )


    def test_unordered_list(self):
        md = """
    - Item one
    - Item with **bold**
    - Item with _italic_ and `code`
    """

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><ul>"
            "<li>Item one</li>"
            "<li>Item with <b>bold</b></li>"
            "<li>Item with <i>italic</i> and <code>code</code></li>"
            "</ul></div>",
        )


    def test_blockquote(self):
        md = """
    > This is a quote
    > spanning multiple lines with **bold**
    """

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><blockquote>This is a quote spanning multiple lines with <b>bold</b></blockquote></div>",
        )
   

    def test_ordered_list(self):
        md = """
    1. First item
    2. Second item with _italic_
    3. Third item
    """

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><ol>"
            "<li>First item</li>"
            "<li>Second item with <i>italic</i></li>"
            "<li>Third item</li>"
            "</ol></div>",
        )




if __name__ == "__main__":
    unittest.main()