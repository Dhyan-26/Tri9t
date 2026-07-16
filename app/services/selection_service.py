from sqlalchemy.orm import Session
from app.models.version import Version
from app.models.selection import Selection
from app.models.selection_node import SelectionNode
from app.models.db_node import DBNode


def create_selection(db: Session, version_id: int, node_ids: list[int]):
    """
    Creates a selection and links it to the selected nodes.

    Returns:
        selection_id
    """

    # Create the selection
    selection = Selection(
        version_id=version_id
    )

    db.add(selection)
    db.commit()
    db.refresh(selection)

    # Link every selected node
    for node_id in node_ids:
        selection_node = SelectionNode(
            selection_id=selection.id,
            node_id=node_id
        )

        db.add(selection_node)

    db.commit()

    return selection.id

def get_selection(db: Session, selection_id: int):

    selection_nodes = (
        db.query(SelectionNode)
        .filter(SelectionNode.selection_id == selection_id)
        .all()
    )

    nodes = []

    for item in selection_nodes:

        node = (
            db.query(DBNode)
            .filter(DBNode.id == item.node_id)
            .first()
        )

        if node:

            descendants = get_descendants(
                db,
                node
            )

            nodes.extend(descendants)
    unique_nodes = {}

    for node in nodes:
        unique_nodes[node.id] = node

    return list(unique_nodes.values())

    return nodes

def build_selection_context(db: Session, selection_id: int):

    nodes = get_selection(db, selection_id)

    context = ""

    for node in nodes:

        if not node.body.strip():
            continue

        context += "=" * 50 + "\n"
        context += f"Section: {node.heading}\n\n"
        context += "Content:\n"
        context += node.body.strip()
        context += "\n\n"

    return context

def get_descendants(db: Session, node: DBNode):

    nodes = [node]

    children = (
        db.query(DBNode)
        .filter(DBNode.parent_id == node.id)
        .all()
    )

    for child in children:
        nodes.extend(
            get_descendants(db, child)
        )

    return nodes