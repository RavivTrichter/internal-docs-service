from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Internal Docs Service", version="1.4.1")
templates = Jinja2Templates(directory="templates")

DOCS_LINKS = {
    "getting-started": "/docs/getting-started",
    "authentication": "/docs/api/authentication",  # BUG: should be /docs/api/auth
    "rate-limiting": "/docs/api/rate-limiting",
    "webhooks": "/docs/api/webhooks",
}

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "links": DOCS_LINKS
    })

@app.get("/docs/api/auth")
async def auth_docs():
    return {"title": "Authentication Guide", "content": "Use Bearer tokens..."}
