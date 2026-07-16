from pydantic import BaseModel


class SelectionRequest(BaseModel):
    version_id: int
    node_ids: list[int]