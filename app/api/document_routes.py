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
from app.services.selection_service import get_selection
from app.schemas.generation_schema import GenerationRequest
from app.schemas.generation_schema import GenerationResponse
from app.services.generation_service import generate_from_selection
from app.services.generation_service import get_generation
from app.services.generation_service import check_generation_stale
from app.schemas.generation_schema import StaleResponse
from fastapi import APIRouter, Depends, HTTPException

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

@router.get(
    "/selection/{selection_id}",
    response_model=list[NodeResponse]
)
def get_selection_api(
    selection_id: int,
    db: Session = Depends(get_db)
):
    return get_selection(db, selection_id)

@router.post("/generate")
def generate_api(
    request: GenerationRequest,
    db: Session = Depends(get_db)
):

    generation_id = generate_from_selection(
        db,
        request.selection_id
    )

    return {
        "generation_id": generation_id,
        "message": "Test cases generated successfully."
    }

@router.get(
    "/generation/{generation_id}",
    response_model=GenerationResponse
)
def get_generation_api(
    generation_id: int,
    db: Session = Depends(get_db)
):
    generation = get_generation(db, generation_id)

    if generation is None:
        raise HTTPException(
            status_code=404,
            detail="Generation not found"
        )

    return generation


@router.get(
    "/generation/{generation_id}/stale",
    response_model=StaleResponse
)
def generation_stale_api(
    generation_id: int,
    old_version: int,
    new_version: int,
    db: Session = Depends(get_db)
):
    return check_generation_stale(
        db,
        generation_id,
        old_version,
        new_version
    )