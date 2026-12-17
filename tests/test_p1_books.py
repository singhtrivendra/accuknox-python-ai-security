from src.p1_books import normalize


def test_author_list_is_joined():
    book = normalize({"title": "Learning Python", "author_name": ["Mark Lutz", "David Ascher"]})
    assert book["author"] == "Mark Lutz, David Ascher"


def test_missing_author_becomes_unknown():
    book = normalize({"title": "X"})
    assert book["author"] == "Unknown"


def test_missing_title_returns_none():
    assert normalize({"author_name": ["A"]}) is None