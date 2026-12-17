from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.schemas import SearchResponse, SuggestionResponse
from app.services.search_service import SearchService
from app.services.history_service import HistoryService

search_service = SearchService()
history_service = HistoryService()

@asynccontextmanager
async def lifespan(app: FastAPI):
    history_service.initialize()
    yield

app = FastAPI(
    title="SearchX API",
    description="Backend API for the SearchX search engine.",
    version="1.0.0",
    lifespan=lifespan,
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="SearchX API",
    description="Search engine backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "SearchX API is running", "docs": "/docs"}

@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "SearchX backend"}

@app.get("/api/search", response_model=SearchResponse)
async def search(
    q: str = Query(..., min_length=1, max_length=600),
    page: int = Query(1, ge=1, le=10),
    count: int = Query(10, ge=1, le=20),
):
    query = q.strip()
    if not query:
        raise HTTPException(status_code=422, detail="Search query cannot be empty.")
    try:
        payload = await search_service.search(query, page=page, count=count)
        history_service.add(query)
        return payload
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=502, detail="The search provider could not complete the request.")

@app.get("/api/suggestions", response_model=SuggestionResponse)
async def suggestions(q: str = Query("", max_length=100)):
    return {"suggestions": search_service.suggest(q)}

@app.get("/api/history")
async def history(limit: int = Query(10, ge=1, le=50)):
    return {"history": history_service.latest(limit)}

@app.delete("/api/history")
async def clear_history():
    history_service.clear()
    return {"message": "Search history cleared."}

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})
