class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Subclasses must implement to_html")
    
    def props_to_html(self):
        if not self.props:
            return ""

        parts = []
        for key, value in self.props.items():
            parts.append(f'{key}="{value}"')

        return " " + " ".join(parts)

    def __repr__(self):
        return(
                f"HTMLNode(tag={self.tag}, "
                f"value={self.value}, "
                f"children={self.children}, "
                f"props={self.props})"
            )

class LeafNode(HTMLNode):
    def __init__(self, tag, value,  props=None):
        super().__init__(tag=tag, value=value, children=None, props=props)


    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value")

        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    
    def __repr__(self):
        return(
                f"LeafNode(tag={self.tag}, "
                f"value={self.value}, "
                f"props={self.props})"
                )

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        # value is always None for ParentNode
        super().__init__(tag=tag, value=None, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("ParentNode must have a tag")

        if self.children is None:
            raise ValueError("ParentNode must have children")

        # Render children recursively
        children_html = ""
        for child in self.children:
            children_html += child.to_html()

        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"

    def __repr__(self):
        return (
            f"ParentNode(tag={self.tag}, "
            f"children={self.children}, "
            f"props={self.props})"
        )

