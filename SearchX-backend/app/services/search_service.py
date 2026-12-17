
import os
from pathlib import Path
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
from app.dsa.trie import Trie
from app.dsa.cache import TTLCache
from app.dsa.top_k import select_top_k


class SearchService:
    def __init__(self):
        self.cache = TTLCache(ttl_seconds=300, max_items=100)
        self.trie = Trie()

        for term in [
            "artificial intelligence",
            "machine learning",
            "python programming",
            "data structures and algorithms",
            "latest technology news",
            "web development",
            "computer science",
            "science and space",
        ]:
            self.trie.insert(term)

    async def search(self, query: str, page: int = 1, count: int = 10):
        api_key = os.getenv("TAVILY_API_KEY", "").strip()

        if not api_key:
            raise RuntimeError(
                "TAVILY_API_KEY is missing. Add it to backend/.env."
            )

        cache_key = f"{query.lower()}:{page}:{count}"

        cached = self.cache.get(cache_key)
        if cached is not None:
            return cached

        client = TavilyClient(api_key=api_key)

        try:
            data = client.search(
                query=query,
                search_depth="basic",
                max_results=count,
                topic="general",
                include_images=True,
            )   
        except Exception as exc:
            raise RuntimeError(f"Tavily search failed: {exc}") from exc

        raw_results = data.get("results", [])

        selected = select_top_k(raw_results, count)

        results = []

        for item in selected:
            url = item.get("url", "")

            results.append({
                "title": item.get("title", "Untitled result"),
                "url": url,
                "description": item.get("content", ""),
                "displayed_url": (
                    url.replace("https://", "")
                    .replace("http://", "")
                    .rstrip("/")
                ),
            })

        payload = {
            "query": query,
            "results": results,
            "images": data.get("images", []),
            "total": len(results),
            "page": page,
            "provider": "Tavily Search",
        }

        self.cache.set(cache_key, payload)
        self.trie.insert(query.lower())

        return payload

    def suggest(self, prefix: str):
        if not prefix.strip():
            return self.trie.popular_defaults(6)

        return self.trie.search(prefix.strip().lower(), limit=6)
