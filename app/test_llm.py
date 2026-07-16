from app.database import SessionLocal
from app.services.selection_service import build_selection_context
from app.services.llm_service import generate_test_cases

db = SessionLocal()

try:

    context = build_selection_context(db, 1)

    result = generate_test_cases(context)

    print(result)

finally:
    db.close()