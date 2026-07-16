from app.database import SessionLocal

from app.services.version_service import (
    get_version_map,
    compare_versions,
)

from app.services.generation_service import (
    is_generation_stale,
)

db = SessionLocal()

try:

    old_map = get_version_map(db, 1)
    new_map = get_version_map(db, 2)

    comparison = compare_versions(old_map, new_map)

    stale = is_generation_stale(
        db,
        generation_id=1,
        modified_sections=comparison["modified"]
    )

    print(comparison["modified"])
    print("Generation stale:", stale)

finally:
    db.close()