from app.services.ingestion import ingest_document

ingest_document(
    "data/ct200_manual.pdf",
    "CT200 Manual",
    1
)