from app.database import SessionLocal

from app.models.document import Document
from app.models.version import Version

from app.parser.pdf_parser import parse_pdf
from app.services.tree_writer import save_tree


def ingest_document(pdf_path, document_name, version_number):

    db = SessionLocal()

    try:

        print("Parsing PDF...")
        nodes = parse_pdf(pdf_path)

        # Create document
        document = Document(name=document_name)
        db.add(document)
        db.commit()
        db.refresh(document)

        # Create version
        version = Version(
            version_number=version_number,
            document_id=document.id
        )

        db.add(version)
        db.commit()
        db.refresh(version)

        # Save every root node
        for node in nodes:
            save_tree(db, node, version.id)

        print("Document successfully ingested!")

    finally:
        db.close()