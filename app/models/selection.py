from sqlalchemy import Column, Integer, ForeignKey, DateTime
from datetime import datetime

from app.database import Base


class Selection(Base):
    __tablename__ = "selections"

    id = Column(Integer, primary_key=True, index=True)

    version_id = Column(
        Integer,
        ForeignKey("versions.id")
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )