from pydantic import BaseModel
from typing import Optional


class NodeResponse(BaseModel):
    id: int
    heading: str
    level: int
    body: str
    parent_id: Optional[int]

    class Config:
        from_attributes = True