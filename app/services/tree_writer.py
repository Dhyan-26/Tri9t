from app.models.db_node import DBNode
from app.utils.hashing import generate_hash 


def save_tree(db, node, version_id, parent_id=None):
    """
    Save a parsed Node tree into the database using DFS Preorder.
    """

    db_node = DBNode(
        heading=node.heading,
        level=node.level,
        body=node.body,
        content_hash=generate_hash(
        node.heading + node.body
        ),
        version_id=version_id,
        parent_id=parent_id,
    )

    db.add(db_node)
    db.commit()
    db.refresh(db_node)

    # Save children
    for child in node.children:
        save_tree(db, child, version_id, db_node.id)