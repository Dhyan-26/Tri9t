from pydantic import BaseModel


class VersionComparisonResponse(BaseModel):
    added: list[str]
    modified: list[str]
    deleted: list[str]
    unchanged: list[str]