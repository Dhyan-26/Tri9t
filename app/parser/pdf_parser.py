import re
import fitz

from app.models.node import Node


def get_level(heading: str) -> int:
    """
    Determine heading level from numbering.
    Examples:
    1. -> Level 1
    1.1 -> Level 2
    2.1.1.1 -> Level 4
    """
    match = re.match(r"^(\d+(?:\.\d+)*)", heading)

    if not match:
        return 0

    return match.group(1).count(".") + 1


def parse_pdf(pdf_path):
    doc = fitz.open(pdf_path)

    nodes = []
    current_node = None
    node_id = 1
    stack = []

    for page in doc:
        blocks = page.get_text("dict")["blocks"]

        for block in blocks:
            if "lines" not in block:
                continue

            for line in block["lines"]:
                text = ""

                is_bold = False
                max_size = 0

                for span in line["spans"]:
                    text += span["text"]

                    if "Bold" in span["font"]:
                        is_bold = True

                    max_size = max(max_size, span["size"])

                text = text.strip()

                if not text:
                    continue

                # Ignore document title
                if max_size >= 20:
                    continue

                # Detect headings
                if is_bold and re.match(r"^\d", text):

                    if current_node:

                        # Remove nodes until we find the correct parent
                        while stack and stack[-1].level >= current_node.level:
                            stack.pop()

                        # If stack is not empty, top is the parent
                        if stack:
                            current_node.parent = stack[-1]
                            stack[-1].children.append(current_node)
                        else:
                            nodes.append(current_node)

                        # Push current node onto the stack
                        stack.append(current_node)

                    current_node = Node(
                        id=node_id,
                        heading=text,
                        level=get_level(text)
                    )

                    node_id += 1

                else:
                    if current_node:
                        current_node.body += text + " "

    if current_node:

        while stack and stack[-1].level >= current_node.level:
            stack.pop()

        if stack:
            current_node.parent = stack[-1]
            stack[-1].children.append(current_node)
        else:
            nodes.append(current_node)

        stack.append(current_node)

    doc.close()

    return nodes


def print_tree(node, indent=0):
    print("    " * indent + f"📁 {node.heading}")

    for child in node.children:
        print_tree(child, indent + 1)


if __name__ == "__main__":

    nodes = parse_pdf("data/ct200_manual.pdf")

    print("\nDocument Structure\n")

    for node in nodes:
        print_tree(node)