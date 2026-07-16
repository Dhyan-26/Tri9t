from pydantic import BaseModel
from datetime import datetime


class GenerationRequest(BaseModel):
    selection_id: int


class GenerationResponse(BaseModel):
    id: int
    selection_id: int
    content: str
    created_at: datetime

    class Config:
        from_attributes = True