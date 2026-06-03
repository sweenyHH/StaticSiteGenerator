
from htmlnode import LeafNode
from textnode import TextNode, TextType
import re

def text_node_to_html_node(node):
    match node.text_type:
        case TextType.BOLD:
            return LeafNode("b", node.text)
        case TextType.ITALIC:
            return LeafNode("i", node.text)
        case TextType.CODE:
            return LeafNode("code", node.text)
        case TextType.LINKS:
            props = "" if node.url is None else node.url
            return LeafNode("a", node.text,{"href": props})
        case TextType.IMAGES:
            url = "" if node.url is None else node.url
            props = "" if node.text is None else node.text
            return LeafNode("img", "", {"src": url, "alt": props})
        case TextType.PLAIN:
            return LeafNode(None, node.text)
    raise Exception("Unknown TextType")


def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType
) -> list[TextNode]:

    new_nodes = []

    for node in old_nodes:
        # ✅ Only split TEXT nodes
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)

        # ✅ If no delimiter found → keep node as-is
        if len(parts) == 1:
            new_nodes.append(node)
            continue

        # ✅ If uneven number → missing closing delimiter
        if len(parts) % 2 == 0:
            raise Exception(f"Invalid markdown syntax: missing closing delimiter '{delimiter}'")

        # ✅ Build new nodes
        for i in range(len(parts)):
            text = parts[i]

            if text == "":
                continue  # skip empty pieces

            # even index → normal text
            if i % 2 == 0:
                new_nodes.append(TextNode(text, TextType.PLAIN))
            else:
                new_nodes.append(TextNode(text, text_type))

    return new_nodes
    
def extract_markdown_images(text):
    #matches = re.findall(r"!\[(.*?)]\((.*?)\)", text)
    matches = re.findall(r"!\[([^\[\]]*)]\(([^()]*)\)", text)
    return matches

def extract_markdown_links(text):
    #matches = re.findall(r"\[(.*?)]\((.*?)\)", text)
    matches = re.findall(r"(?<!!)\[([^\[\]]*)]\(([^()]*)\)", text)
    return matches


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue

        text = node.text
        links = extract_markdown_links(text)

        if not links:
            new_nodes.append(node)
            continue

        for link_text, url in links:
            split_text = text.split(f"[{link_text}]({url})", 1)

            # before
            if split_text[0]:
                new_nodes.append(TextNode(split_text[0], TextType.PLAIN))

            # link node
            new_nodes.append(TextNode(link_text, TextType.LINKS, url))

            # continue processing remainder
            text = split_text[1]

        if text:
            new_nodes.append(TextNode(text, TextType.PLAIN))

    return new_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue

        text = node.text
        images = extract_markdown_images(text)

        if not images:
            new_nodes.append(node)
            continue

        for alt_text, url in images:
            split_text = text.split(f"![{alt_text}]({url})", 1)

            # before
            if split_text[0]:
                new_nodes.append(TextNode(split_text[0], TextType.PLAIN))

            # image node
            new_nodes.append(TextNode(alt_text, TextType.IMAGES, url))

            # continue processing remainder
            text = split_text[1]

        if text:
            new_nodes.append(TextNode(text, TextType.PLAIN))

    return new_nodes


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.PLAIN)]

    # Order is important!
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)

    return nodes
