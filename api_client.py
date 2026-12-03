import json
import urllib.parse
import urllib.request

BASE_URL = "https://openlibrary.org"


def search_books(query, limit=10):
    params = urllib.parse.urlencode({"q": query, "limit": limit})
    url = f"{BASE_URL}?{params}"

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "BookVaultCLI/1.0 (https://github.com)"},
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        if response.status != 200:
            raise RuntimeError(f"Unexpected API status: {response.status}")
        payload = json.loads(response.read().decode("utf-8"))

    cleaned_books = []
    for doc in payload.get("docs", []):
        title = doc.get("title", "").strip()
        if not title:
            continue

        authors = doc.get("author_name") or ["Unknown Author"]
        cleaned_books.append({
            "title": title,
            "author": ", ".join(authors[:2]),
            "publication_year": doc.get("first_publish_year"),
        })

    return cleaned_books
