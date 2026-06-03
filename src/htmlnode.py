


# create a class called HTMLNode with 4 properties 
class HTMLNode:

    def __init__ (self, tag=None, value=None, children=None, props=None):

        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

# creates and output to allow debugging the self.props of the htmlnode

    def props_to_html(self):
        if self.props is None or self.props == "":
            return ""
        return " " + " ".join(list(map(lambda item: f"{item[0]}=\"{item[1]}\"" , self.props.items())))

# create a class called LeafNode as Child Class of HTML Node with no children allowed but with value and tag 

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag, value=value, props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError("value is required for a leaf node")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        print(self.children)
        if self.tag is None:
            raise ValueError("ParentNode.tag is None")
        if self.children is None:
            raise ValueError("ParentNode.children is None")
        children_leaf_nodes_string = "".join(list(map(lambda c: c.to_html(), self.children)))
        return f"<{self.tag}{self.props_to_html()}>{children_leaf_nodes_string}</{self.tag}>"

        

