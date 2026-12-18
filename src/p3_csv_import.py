import csv

CSV_PATH = "data/users.csv"


def read_users_csv():
    with open(CSV_PATH,"r",newline="") as f:
        return list(csv.DictReader(f))