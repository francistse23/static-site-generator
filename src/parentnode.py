from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(
            self,
            tag: str,
            children: list[HTMLNode],
            props: dict[str, str] | None = None,
        ):
         super().__init__(tag=tag, children=children, props=props)
         
    def to_html(self):
        if self.tag is None:
            raise ValueError("Error: tag is missing")
        if self.children is None:
            raise ValueError("Error: children cannot be empty")
        children_html = ""
        for child in self.children:
            children_html += child.to_html()
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"