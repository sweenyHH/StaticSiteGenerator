from enum import Enum
from htmlnode import LeafNode 

# creates an enum called TextType with given text types
class TextType(Enum):
    PLAIN = "plain"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINKS = "link"
    IMAGES = "image"

class TextNode:

# create a class called TextNode with 3 properties 
    def __init__ (self, text, text_type, url=None):

        self.text = text
        self.text_type = text_type
        self.url = url

# that compares self to another TextNode instance (other) and returns True if all of their properties are equal.
    def __eq__(self, other):
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

# returns a string representation of the TextNode object.
    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"


#


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if text_node.text_type == TextType.PLAIN:
        return LeafNode(None, text_node.text)

    elif text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)

    elif text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)

    elif text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)

    elif text_node.text_type == TextType.LINKS:
        return LeafNode(
            "a",
            text_node.text,
            {"href": text_node.url}
        )

    elif text_node.text_type == TextType.IMAGES:
        return LeafNode(
            "img",
            "",
            {
                "src": text_node.url,
                "alt": text_node.text
            }
        )

    else:
        raise Exception("Invalid TextType")
    
    