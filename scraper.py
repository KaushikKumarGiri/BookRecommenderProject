import requests
import pandas as pd

def scrape_books_from_openlibrary(subject="science_fiction", limit=20):
    url = f"https://openlibrary.org/subjects/{subject}.json?limit={limit}"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()
    except:
        return pd.DataFrame(columns=["title", "summary"])

    books = []
    for book in data.get("works", []):
        title = book.get("title", "No Title")
        desc = book.get("description")

        if isinstance(desc, dict):
            summary = desc.get("value", "")
        else:
            summary = desc or ""

        if summary == "":
            summary = "No description available."

        books.append({"title": title, "summary": summary})

    return pd.DataFrame(books)
