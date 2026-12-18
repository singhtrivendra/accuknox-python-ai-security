import csv

from src.db import get_connection, create_schema

CSV_PATH = "data/users.csv"


def read_users_csv():
    with open(CSV_PATH, "r", newline="") as f:
        return list(csv.DictReader(f))


def clean_user(raw):
    name = raw.get("name")
    email = raw.get("email")
    if not name or not email:
        return None
    return raw


def save_users(conn, users):
    new_count = 0
    for user in users:
        cursor = conn.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (user["name"], user["email"]),
        )
        if cursor.rowcount > 0:
            new_count += 1
    conn.commit()
    return new_count


def main():
    raw_users = read_users_csv()

    users = []
    for raw in raw_users:
        cleaned = clean_user(raw)
        if cleaned is not None:
            users.append(cleaned)

    conn = get_connection()
    create_schema(conn)
    new_count = save_users(conn, users)
    print(f"Read {len(users)} valid users, saved {new_count} new")
    conn.close()


if __name__ == "__main__":
    main()