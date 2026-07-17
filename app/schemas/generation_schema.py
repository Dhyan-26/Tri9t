from pydantic import BaseModel
from datetime import datetime


class GenerationRequest(BaseModel):
    selection_id: int

class StaleResponse(BaseModel):
    generation_id: int
    old_version: int
    new_version: int
    stale: bool

class GenerationResponse(BaseModel):
    id: int
    selection_id: int
    content: str
    created_at: datetime

    class Config:
        from_attributes = True