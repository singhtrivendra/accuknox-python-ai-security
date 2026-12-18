from src.db import get_connection, create_schema
from src.p3_csv_import import clean_user, save_users


def test_valid_user_stays_valid():
    row = {"name": "Asha Patel", "email": "asha@example.com"}
    assert clean_user(row) == row


def test_missing_name_is_rejected():
    assert clean_user({"name": "", "email": "sneha@example.com"}) is None


def test_missing_email_is_rejected():
    assert clean_user({"name": "Arjun Rao", "email": ""}) is None


def test_saving_twice_does_not_duplicate():
    conn = get_connection(":memory:")
    create_schema(conn)
    users = [{"name": "Test User", "email": "test@example.com"}]

    first = save_users(conn, users)
    second = save_users(conn, users)

    assert first == 1
    assert second == 0