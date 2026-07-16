from app.database import Base, engine

# Import all models
from app.models.document import Document
from app.models.version import Version
from app.models.db_node import DBNode


def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database created successfully!")


if __name__ == "__main__":
    init_db()