import pytest
import requests
import responses

from src.db import get_connection, create_schema
from src.p1_books import normalize, save_books, get_books, fetch_books, API_URL


def test_author_list_is_joined():
    book = normalize({"title": "Learning Python", "author_name": ["Mark Lutz", "David Ascher"]})
    assert book["author"] == "Mark Lutz, David Ascher"


def test_missing_author_becomes_unknown():
    book = normalize({"title": "X"})
    assert book["author"] == "Unknown"


def test_missing_title_returns_none():
    assert normalize({"author_name": ["A"]}) is None


def test_saving_twice_does_not_duplicate():
    conn = get_connection(":memory:")
    create_schema(conn)
    books = [{"title": "A", "author": "X", "publication_year": 2000}]

    first = save_books(conn, books)
    second = save_books(conn, books)

    assert first == 1
    assert second == 0


def test_sql_injection_text_is_stored_safely():
    conn = get_connection(":memory:")
    create_schema(conn)
    evil = "Robert'); DROP TABLE books;--"

    save_books(conn, [{"title": evil, "author": "X", "publication_year": None}])

    assert get_books(conn)[0]["title"] == evil


@responses.activate
def test_fetch_returns_list_of_books():
    responses.get(API_URL, json={"docs": [{"title": "Fluent Python"}]})

    books = fetch_books("python")

    assert books == [{"title": "Fluent Python"}]


@responses.activate
def test_fetch_raises_when_api_fails():
    responses.get(API_URL, status=500)

    with pytest.raises(requests.HTTPError):
        fetch_books("python")