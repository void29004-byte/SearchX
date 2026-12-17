from pydantic import BaseModel
from typing import List, Optional

class SearchResult(BaseModel):
    title: str
    url: str
    description: str = ""
    displayed_url: str = ""

class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]
    total: int
    page: int
    provider: str = "Brave Search"

class SuggestionResponse(BaseModel):
    suggestions: List[str]
