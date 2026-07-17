from sqlalchemy.orm import Session
from app.models.generation import Generation
from app.models.selection_node import SelectionNode
from app.models.db_node import DBNode
from app.services.selection_service import build_selection_context
from app.services.llm_service import generate_test_cases
from app.models.generation import Generation
from sqlalchemy import select
from app.services.version_service import (
    get_version_map,
    compare_versions
)

def save_generation(
    db: Session,
    selection_id: int,
    content: str
):

    generation = Generation(
        selection_id=selection_id,
        content=content
    )

    db.add(generation)
    db.commit()
    db.refresh(generation)

    return generation.id


def generate_from_selection(
    db: Session,
    selection_id: int
):
    # Build prompt context
    context = build_selection_context(db, selection_id)

    # Generate using Groq
    generated_content = generate_test_cases(context)

    # Save to database
    generation_id = save_generation(
        db,
        selection_id,
        generated_content
    )

    return generation_id

def is_generation_stale(
    db: Session,
    generation_id: int,
    modified_sections: list[str]
):
    # Find the generation
    generation = (
        db.query(Generation)
        .filter(Generation.id == generation_id)
        .first()
    )

    if generation is None:
        return False

    # Get all selected nodes for this generation
    selection_nodes = (
        db.query(SelectionNode)
        .filter(
            SelectionNode.selection_id == generation.selection_id
        )
        .all()
    )

    # Convert modified sections to a set for fast lookup
    modified_sections = set(modified_sections)

    # Collect all node IDs
    node_ids = [
        selection_node.node_id
        for selection_node in selection_nodes
    ]

    # Fetch all nodes in ONE query
    nodes = (
        db.query(DBNode)
        .filter(DBNode.id.in_(node_ids))
        .all()
    )

    # Collect all selected section numbers
    selected_sections = {
        node.section_number
        for node in nodes
    }

    # If the two sets overlap, the generation is stale
    return not selected_sections.isdisjoint(modified_sections)

def get_generation(db: Session, generation_id: int):
    return (
        db.query(Generation)
        .filter(Generation.id == generation_id)
        .first()
    )
    
def check_generation_stale(
    db: Session,
    generation_id: int,
    old_version: int,
    new_version: int
):
    old_map = get_version_map(db, old_version)
    new_map = get_version_map(db, new_version)

    comparison = compare_versions(old_map, new_map)

    stale = is_generation_stale(
        db,
        generation_id,
        comparison["modified"]
    )

    return {
        "generation_id": generation_id,
        "old_version": old_version,
        "new_version": new_version,
        "stale": stale
    }