from app.database import SessionLocal
from app.services.version_service import (
    get_version_map,
    compare_versions
)

db = SessionLocal()

try:
    old_map = get_version_map(db, 1)
    new_map = get_version_map(db, 2)

    result = compare_versions(old_map, new_map)

    print(result)

finally:
    db.close()