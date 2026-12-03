import argparse
import urllib.error

from api_client import search_books
from database import BookRepository


def render_table(rows):
    if not rows:
        print("No books stored in the database yet.")
        return

    header = f"{'ID':<4} | {'Title':<38} | {'Author':<26} | {'Year'}"
    print("\n" + header)
    print("-" * len(header))

    for book_id, title, author, year in rows:
        display_title = (title[:35] + "...") if len(title) > 38 else title
        display_author = (author[:23] + "...") if len(author) > 26 else author
        display_year = str(year) if year else "N/A"
        print(f"{book_id:<4} | {display_title:<38} | {display_author:<26} | {display_year}")
    print()


def main():
    parser = argparse.ArgumentParser(description="Fetch books from REST API and store in SQLite.")
    parser.add_argument("-q", "--query", default="software engineering", help="Search topic")
    parser.add_argument("-l", "--limit", type=int, default=5, help="Max records to fetch")
    args = parser.parse_args()

    repo = BookRepository()

    try:
        print(f"Fetching up to {args.limit} books for '{args.query}'...")
        books = search_books(query=args.query, limit=args.limit)
        added = repo.save_books(books)
        print(f"Done. {added} new record(s) inserted ({len(books) - added} duplicates skipped).")
    except (urllib.error.URLError, TimeoutError, RuntimeError) as err:
        print(f"API fetch failed ({err}). Showing existing local records instead:")

    stored_books = repo.fetch_all()
    render_table(stored_books)


if __name__ == "__main__":
    main()
