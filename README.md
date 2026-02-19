# Internal Docs Service

Internal API documentation service for engineering teams. Serves auto-generated API docs from OpenAPI specs.

## Tech Stack
- Python 3.11 / FastAPI
- Markdown rendering
- Internal network only (no external access)

## Running locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
