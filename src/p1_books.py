import requests

from src.db import get_connection, create_schema

API_URL = "https://openlibrary.org/search.json"


def normalize(raw):
    title = raw.get("title")
    if not title:
        return None

    authors = raw.get("author_name")
    if authors:
        author = ", ".join(authors)
    else:
        author = "Unknown"

    year = raw.get("first_publish_year")

    return {"title": title, "author": author, "publication_year": year}


def fetch_books(query, limit=10):
    response = requests.get(API_URL, params={"q": query, "limit": limit}, timeout=10)
    response.raise_for_status()
    data = response.json()
    return data.get("docs", [])


def save_books(conn, books):
    new_count = 0
    for book in books:
        cursor = conn.execute(
            "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
            (book["title"], book["author"], book["publication_year"]),
        )
        if cursor.rowcount > 0:
            new_count += 1
    conn.commit()
    return new_count


def get_books(conn):
    return conn.execute(
        "SELECT title, author, publication_year FROM books ORDER BY publication_year"
    ).fetchall()


def display(rows):
    if not rows:
        print("No books found.")
        return

    print(f"{'Title':<45} {'Author':<30} Year")
    print("-" * 82)
    for row in rows:
        year = row["publication_year"] or "-"
        print(f"{row['title'][:44]:<45} {row['author'][:29]:<30} {year}")


def main():
    query = "python"
    limit = 10

    raw_books = fetch_books(query, limit)

    books = []
    for raw in raw_books:
        book = normalize(raw)
        if book is not None:
            books.append(book)

    conn = get_connection()
    create_schema(conn)
    new_count = save_books(conn, books)
    print(f"Fetched {len(books)}, saved {new_count} new")

    display(get_books(conn))
    conn.close()


if __name__ == "__main__":
    main()
