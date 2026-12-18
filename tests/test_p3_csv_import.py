from src.p3_csv_import import clean_user


def test_valid_user_stays_valid():
    row = {"name": "Asha Patel", "email": "asha@example.com"}
    assert clean_user(row) == row


def test_missing_name_is_rejected():
    assert clean_user({"name": "", "email": "sneha@example.com"}) is None


def test_missing_email_is_rejected():
    assert clean_user({"name": "Arjun Rao", "email": ""}) is None