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

        # Check if the document already exists
        document = (
        db.query(Document)
        .filter(Document.name == document_name)
        .first()
        )

    # Create it only if it doesn't exist
        if document is None:
            document = Document(name=document_name)

            db.add(document)
            db.commit()
            db.refresh(document)

        # Check if this version already exists
        existing_version = (
            db.query(Version)
            .filter(
                Version.document_id == document.id,
                Version.version_number == version_number
            )
            .first()
        )

        if existing_version is not None:
            raise ValueError(
                f"Version {version_number} already exists for {document_name}."
            )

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

        print(
            f"Document '{document_name}' version {version_number} ingested successfully!"
        )

    finally:
        db.close()