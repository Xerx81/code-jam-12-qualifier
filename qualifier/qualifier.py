from __future__ import annotations
import re
from pprint import pprint
from node import Node

def query_selector_all(node: Node, selector: str) -> list[Node]:
    """
    Given a node, the function will return all nodes, including children,
    that match the given selector.
    """

    def parse_selector(s: str) -> tuple[str | None, str | None, list[str]]:
        """
        Parse a single selector like 'div#id.class1.class2' in any order.
        Returns (tag, id, classes)
        """
        pattern = r"[a-zA-Z][\w-]*|#[\w-]+|\.[\w-]+"
        parts = re.findall(pattern, s)

        tag = None
        id_ = None
        classes = []

        for part in parts:
            if part.startswith("#"):
                id_ = part[1:]
            elif part.startswith("."):
                classes.append(part[1:])
            else:
                tag = part

        return tag, id_, classes

    def matches(n: Node, tag: str | None, id_: str | None, classes: list[str]) -> bool:
        if tag is not None and n.tag != tag:
            return False
        if id_ is not None and n.attributes.get("id") != id_:
            return False
        if classes:
            node_classes = n.attributes.get("class", "").split()
            for cls in classes:
                if cls not in node_classes:
                    return False
        return True

    def dfs(n: Node, selectors: list[tuple[str | None, str | None, list[str]]], result: list[Node]):
        for tag, id_, classes in selectors:
            if matches(n, tag, id_, classes):
                result.append(n)
                break
        for child in n.children:
            dfs(child, selectors, result)

    # Support multiple comma-separated selectors like "div, p"
    raw_selectors = [s.strip() for s in selector.split(",") if s.strip()]
    parsed_selectors = [parse_selector(sel) for sel in raw_selectors]

    result: list[Node] = []
    dfs(node, parsed_selectors, result)
    return result


# Main function
if __name__ == "__main__":
    node = Node(
        tag="div",
        attributes={"id": "topDiv"},
        children=[
            Node(
                tag="div",
                attributes={"id": "innerDiv", "class": "container colour-primary"},
                children=[
                    Node(tag="h1", text="This is a heading!"),
                    Node(
                        tag="p",
                        attributes={"class": "colour-secondary", "id": "innerContent"},
                        text="I have some content within this container also!",
                    ),
                    Node(
                        tag="p",
                        attributes={"class": "colour-secondary", "id": "two"},
                        text="This is another paragraph.",
                    ),
                    Node(
                        tag="p",
                        attributes={"class": "colour-secondary important"},
                        text="This is a third paragraph.",
                    ),
                    Node(
                        tag="a",
                        attributes={"id": "home-link", "class": "colour-primary button"},
                        text="This is a button link.",
                    ),
                ],
            ),
            Node(
                tag="div",
                attributes={"class": "container colour-secondary"},
                children=[
                    Node(
                        tag="p",
                        attributes={"class": "colour-primary"},
                        text="This is a paragraph in a secondary container.",
                    ),
                ],
            ),
        ],
    )

    pprint(query_selector_all(node, "div.container#innerDiv"))
    # print("\n")
    # pprint(query_selector_all(node, "#innerContent"))
    # print("\n")
    # pprint(query_selector_all(node, ".colour-primary"))
