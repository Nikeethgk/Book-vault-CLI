# Book Vault CLI

A lightweight Python ETL utility that fetches book metadata from the Open Library REST API, normalizes the JSON response, stores unique records in a local SQLite database, and renders the catalog in the terminal.

## Features
- **Zero External Dependencies**: Built strictly with Python's standard library (`urllib`, `sqlite3`, `json`, `argparse`).
- **Idempotent Storage**: Uses composite `UNIQUE(title, author)` constraints so repeated runs won't duplicate entries.
- **Graceful Fallback**: Displays locally cached SQLite records if the network or API is unreachable.

   book-vault-cli/
├── database.py      # Handles SQLite schema, deduplication, and queries
├── api_client.py    # Fetches & normalizes JSON book data from Open Library
├── main.py          # CLI entry point tying API + DB + formatted display together
└── README.md        # Clean documentation for your GitHub repo

## Usage

Run with default search parameters:
```bash
python main.py
```

Search for a custom topic and limit:
```bash
python main.py --query "clean code" --limit 5
```

## Sample Output
```text
Fetching up to 5 books for 'clean code'...
Done. 5 new record(s) inserted (0 duplicates skipped).

ID   | Title                                  | Author                     | Year
-----------------------------------------------------------------------------------
1    | Clean Code                             | Nat Natraj          | 2008
2    | The Clean Coder                        | Nat Natraj           | 2011
3    | Clean Architecture                     | Nat Natraj           | 2017
```
