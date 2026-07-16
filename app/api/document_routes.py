from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.node_schema import NodeResponse
from app.services.node_service import get_node
from app.services.node_service import search_nodes
from fastapi import Query

from app.database import get_db
from app.services.document_service import get_all_documents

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