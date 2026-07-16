from sqlalchemy.orm import Session
from app.models.version import Version
from app.models.selection import Selection
from app.models.selection_node import SelectionNode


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