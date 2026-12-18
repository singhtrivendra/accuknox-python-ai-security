import csv

CSV_PATH = "data/users.csv"


def read_users_csv():
    with open(CSV_PATH,"r",newline="") as f:
        return list(csv.DictReader(f))


def clean_user(raw):
    name = raw.get("name")
    email = raw.get("email")
    if not name or not email:
        return None
    return raw
    