from app.database import SessionLocal
from app.services.selection_service import build_selection_context

db = SessionLocal()

try:
    context = build_selection_context(db, 1)

    print(context)

finally:
    db.close()