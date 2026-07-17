from app.services.ingestion import ingest_document

ingest_document(
    "data/ct200_manual_v2.pdf",
    "CT200 Manual",
    2
)