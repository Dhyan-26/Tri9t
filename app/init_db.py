from app.database import Base, engine
from app.models.selection import Selection
from app.models.selection_node import SelectionNode
from app.models.document import Document
from app.models.version import Version
from app.models.db_node import DBNode
from app.models.selection import Selection
from app.models.selection_node import SelectionNode
from app.models.generation import Generation


def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database created successfully!")


if __name__ == "__main__":
    init_db()