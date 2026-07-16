from fastapi import FastAPI
from app.api.document_routes import router as document_router
from app.models.document import Document
from app.models.version import Version
from app.models.db_node import DBNode
from app.models.selection import Selection
from app.models.selection_node import SelectionNode

app = FastAPI(
    title="Tri9T AI Assignment",
    version="1.0.0"
)

app.include_router(document_router)


@app.get("/")
def root():
    return {
        "message": "Tri9T AI Backend Running"
    }