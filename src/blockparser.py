from enum import Enum
from markdownparser import text_to_textnodes, text_node_to_html_node
from htmlnode import ParentNode, HTMLNode, LeafNode
from textnode import TextNode, TextType


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block):
    lines = block.split("\n")

    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH






def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    cleaned_blocks = []

    for block in blocks:
        lines = block.split("\n")

# strip EACH line
        stripped_lines = [line.strip() for line in lines]

        cleaned = "\n".join(stripped_lines).strip()

        if cleaned:
            cleaned_blocks.append(cleaned)

    return cleaned_blocks





def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    parent = ParentNode("div", [])

    for block in blocks:
        block_type = block_to_block_type(block)


        if block_type == BlockType.HEADING:
            node = handle_heading(block)

        elif block_type == BlockType.PARAGRAPH:
            node = handle_paragraph(block)

        elif block_type == BlockType.QUOTE:
            node = handle_quote(block)

        elif block_type == BlockType.UNORDERED_LIST:
            node = handle_unordered_list(block)

        elif block_type == BlockType.ORDERED_LIST:
            node = handle_ordered_list(block)

        elif block_type == BlockType.CODE:
            node = handle_code(block)


        else:
            raise ValueError(f"Unknown block type: {block_type}")

        parent.children.append(node)

    return parent


def handle_heading(block):
    level = 0
    while block[level] == "#":
        level += 1

    text = block[level:].strip()
    children = text_to_children(text)

    return ParentNode(tag=f"h{level}", children=children)


def handle_paragraph(block):
    text = block.replace("\n", " ")
    children = text_to_children(text)

    return ParentNode(tag="p", children=children)


def handle_quote(block):
    lines = block.split("\n")
    cleaned = [line.lstrip("> ").strip() for line in lines]
    text = " ".join(cleaned)

    children = text_to_children(text)

    return ParentNode(tag="blockquote", children=children)


def handle_unordered_list(block):
    lines = block.split("\n")
    list_items = []

    for line in lines:
        text = line[2:].strip()  # removes "- " or "* "
        children = text_to_children(text)
        list_items.append(ParentNode(tag="li", children=children))

    return ParentNode(tag="ul", children=list_items)


def handle_ordered_list(block):
    lines = block.split("\n")
    list_items = []

    for line in lines:
        # remove "1. ", "2. " etc.
        split_index = line.find(".")
        text = line[split_index + 1:].strip()

        children = text_to_children(text)
        list_items.append(ParentNode(tag="li", children=children))

    return ParentNode(tag="ol", children=list_items)


def handle_code(block):
    # remove ``` wrapper
    lines = block.split("\n")

    # strip first and last line (``` markers)
    code_text = "\n".join(lines[1:-1]) + "\n"

    text_node = TextNode(code_text, TextType.PLAIN)
    code_child = text_node_to_html_node(text_node)

    code_node = ParentNode(tag="code", children=[code_child])
    pre_node = ParentNode(tag="pre", children=[code_node])

    return pre_node



def text_to_children(text):
    text_nodes = text_to_textnodes(text)  # you already built this earlier
    children = []

    for node in text_nodes:
        html_node = text_node_to_html_node(node)
        children.append(html_node)

    return children
