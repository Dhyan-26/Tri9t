# Tri9T - Intelligent Test Case Generation from Technical Documents

Tri9T is a backend application that parses engineering PDF documents, stores them in a hierarchical database, tracks document versions, detects changes between versions, and uses a Large Language Model (Groq) to automatically generate QA test cases for selected sections.

---

## Features

- Parse technical PDF documents into a hierarchical tree
- Store documents, versions, and sections in SQLite
- Support multiple document versions
- Compare document versions
- Detect added, modified, deleted, and unchanged sections
- Search document sections
- Create custom section selections
- Generate QA test cases using Groq LLM
- Store generated test cases
- Detect stale test cases when documentation changes
- REST API built using FastAPI

---

## Tech Stack

- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Groq API
- python-dotenv
- PyPDF2 / pdfplumber (depending on your implementation)

---

## Project Structure

```
Tri9T/
│
├── app/
│   ├── api/
│   ├── models/
│   ├── parser/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   ├── database.py
│   ├── init_db.py
│   └── main.py
│
├── data/
│   ├── ct200_manual.pdf
│   └── ct200_manual_v2.pdf
│
├── README.md
├── requirements.txt
├── .gitignore
└── tri9t.db
```

---

## Database Models

- Document
- Version
- DBNode
- Selection
- SelectionNode
- Generation

---

## API Endpoints

### Documents

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/documents` | Get all documents |

### Nodes

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/nodes/{id}` | Get node details |
| GET | `/search?q=` | Search document sections |

### Version Comparison

| Method | Endpoint |
|---------|----------|
| GET | `/versions/compare?old=1&new=2` |

Returns:

- Added sections
- Modified sections
- Deleted sections
- Unchanged sections

### Selection

| Method | Endpoint |
|---------|----------|
| POST | `/selection` |
| GET | `/selection/{id}` |

### Test Case Generation

| Method | Endpoint |
|---------|----------|
| POST | `/generate` |
| GET | `/generation/{id}` |

### Stale Detection

| Method | Endpoint |
|---------|----------|
| GET | `/generation/{id}/stale?old_version=1&new_version=2` |

---

## Setup

Clone the repository

```bash
git clone <repository-url>
cd Tri9T
```

Create virtual environment

```bash
python -m venv .venv
```

Activate environment

### Windows

```bash
.\.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
GROQ_API_KEY=your_api_key_here
```

Initialize the database

```bash
python -m app.init_db
```

Run the application

```bash
uvicorn app.main:app --reload
```

Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Example Workflow

1. Parse and ingest a PDF document.
2. Store document sections in SQLite.
3. Upload a newer version of the same document.
4. Compare both versions.
5. Create a selection of relevant sections.
6. Generate QA test cases using Groq.
7. Store generated test cases.
8. Detect whether generated test cases become stale after documentation updates.

---

## Future Improvements

- JWT Authentication
- PostgreSQL support
- Docker deployment
- CI/CD pipeline
- Unit and integration tests
- Frontend dashboard
- Export generated test cases as PDF or Word

---

## Author

**Dhyan M Setty**

Computer Science Engineering  
CMR Institute of Technology
