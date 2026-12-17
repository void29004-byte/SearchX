# SearchX Backend

FastAPI backend for the SearchX React frontend. Uses Brave Search API for real web results.

## 1. Requirements
- Python 3.10+
- A Brave Search API key

## 2. Install (Windows PowerShell)
Open a terminal in the `backend` folder:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 3. Configure the API key
Copy `.env.example` to `.env`, then add your real key:

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder value:
`BRAVE_API_KEY=your_real_key`

Never share the key, put it in React code, or commit `.env` to GitHub.

Get a key from the Brave Search API dashboard:
https://api-dashboard.search.brave.com/

## 4. Run the backend
```powershell
uvicorn app.main:app --reload
```

Backend: http://127.0.0.1:8000  
Interactive API docs: http://127.0.0.1:8000/docs

## 5. Test endpoints
- `GET /api/health`
- `GET /api/search?q=python`
- `GET /api/suggestions?q=py`
- `GET /api/history`
- `DELETE /api/history`

Example:
`http://127.0.0.1:8000/api/search?q=artificial%20intelligence`

## Frontend integration
Call the backend from React, not Brave directly:

```js
const response = await fetch(
  `http://127.0.0.1:8000/api/search?q=${encodeURIComponent(query)}`
);
const data = await response.json();
```

The response shape:
```json
{
  "query": "python",
  "results": [
    {
      "title": "Python",
      "url": "https://www.python.org/",
      "description": "The official home of the Python programming language.",
      "displayed_url": "www.python.org"
    }
  ],
  "total": 1,
  "page": 1,
  "provider": "Brave Search"
}
```

## DSA concepts implemented
- **Trie:** query autocomplete in `app/dsa/trie.py`
- **HashMap:** TTL search cache in `app/dsa/cache.py`
- **Heap / Priority Queue:** top-K result selection in `app/dsa/top_k.py`
- **SQLite:** persistent search history in `app/services/history_service.py`

Note: Brave supplies the initial relevance ordering. The heap module demonstrates top-K selection while preserving that order; it is not a replacement for a full search-engine ranking algorithm. A custom crawler, inverted index, and PageRank can be added in a later phase.
