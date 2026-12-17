import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[2] / "searchx.db"

class HistoryService:
    def initialize(self):
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS search_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    query TEXT NOT NULL,
                    searched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def add(self, query: str):
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("INSERT INTO search_history (query) VALUES (?)", (query,))
            conn.commit()

    def latest(self, limit: int = 10):
        with sqlite3.connect(DB_PATH) as conn:
            rows = conn.execute(
                "SELECT query, searched_at FROM search_history ORDER BY id DESC LIMIT ?",
                (limit,)
            ).fetchall()
        return [{"query": row[0], "searched_at": row[1]} for row in rows]

    def clear(self):
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("DELETE FROM search_history")
            conn.commit()
