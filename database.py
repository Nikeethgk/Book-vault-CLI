import sqlite3
from pathlib import Path

DEFAULT_DB = Path("library_catalog.db")


class BookRepository:
    def __init__(self, db_path=DEFAULT_DB):
        self.db_path = db_path
        self._init_schema()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_schema(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    publication_year INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(title, author)
                )
            """)
            conn.execute("CREATE INDEX IF NOT EXISTS idx_books_year ON books(publication_year)")

    def save_books(self, records):
        """Inserts new books and ignores duplicates. Returns count of newly added rows."""
        inserted = 0
        with self._connect() as conn:
            cursor = conn.cursor()
            for book in records:
                cursor.execute(
                    """
                    INSERT OR IGNORE INTO books (title, author, publication_year)
                    VALUES (?, ?, ?)
                    """,
                    (book["title"], book["author"], book["publication_year"]),
                )
                inserted += cursor.rowcount
            conn.commit()
        return inserted

    def fetch_all(self):
        with self._connect() as conn:
            cursor = conn.execute(
                "SELECT id, title, author, publication_year FROM books ORDER BY id ASC"
            )
            return cursor.fetchall()
