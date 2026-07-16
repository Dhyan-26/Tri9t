from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.node_schema import NodeResponse
from app.services.node_service import get_node
from app.services.node_service import search_nodes
from fastapi import Query
from app.schemas.version_schema import VersionComparisonResponse
from app.services.version_service import compare_document_versions
from app.database import get_db
from app.services.document_service import get_all_documents
from app.schemas.selection_schema import SelectionRequest
from app.services.selection_service import create_selection

router = APIRouter()


@router.get("/documents")
def get_documents(db: Session = Depends(get_db)):
    return get_all_documents(db)

@router.get("/nodes/{node_id}", response_model=NodeResponse)

def get_single_node(
    node_id: int,
    db: Session = Depends(get_db)
):
    return get_node(db, node_id)
@router.get("/search", response_model=list[NodeResponse])

def search(
    q: str = Query(...),
    db: Session = Depends(get_db)
):
    return search_nodes(db, q)

@router.get(
    "/versions/compare",
    response_model=VersionComparisonResponse
)
def compare_versions_api(
    old: int,
    new: int,
    db: Session = Depends(get_db)
):
    return compare_document_versions(db, old, new)

@router.post("/selection")
def create_selection_api(
    request: SelectionRequest,
    db: Session = Depends(get_db)
    ):
    selection_id = create_selection(
        db,
        request.version_id,
        request.node_ids
    )

    return {
        "selection_id": selection_id,
        "message": "Selection created successfully."
    }