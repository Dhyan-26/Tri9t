from sqlalchemy import Column, Integer, String, Text, ForeignKey

from app.database import Base


class DBNode(Base):
    __tablename__ = "nodes"

    id = Column(Integer, primary_key=True, index=True)

    heading = Column(String)

    section_number = Column(String)

    level = Column(Integer)

    body = Column(Text)

    content_hash = Column(String)

    version_id = Column(Integer, ForeignKey("versions.id"))

    parent_id = Column(Integer, ForeignKey("nodes.id"), nullable=True)