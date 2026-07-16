from sqlalchemy.orm import Session

from app.models.document import Document


def get_all_documents(db: Session):
    return db.query(Document).all()