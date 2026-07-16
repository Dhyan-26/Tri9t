from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.db_node import DBNode


def get_node(db: Session, node_id: int):
    return db.query(DBNode).filter(DBNode.id == node_id).first()


def search_nodes(db: Session, query: str):
    return (
        db.query(DBNode)
        .filter(
            or_(
                DBNode.heading.ilike(f"%{query}%"),
                DBNode.body.ilike(f"%{query}%")
            )
        )
        .all()
    )