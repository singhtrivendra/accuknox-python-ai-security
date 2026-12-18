## Problem 1: Books API → SQLite → display

Fetches books from the Open Library API, stores them in SQLite and prints them as a table.

**How it works:** `fetch_books()` calls the API → `normalize()` cleans each record → `save_books()` stores them → `display()` prints the table.

### Run it

```bash
python -m src.p1_books
```

The query (`"python"`) and limit (`10`) are fixed inside `main()` — edit those two lines in `src/p1_books.py` to search for something else.

Expected output (first run):

```
Fetched 10, saved 10 new
Title                                         Author                         Year
----------------------------------------------------------------------------------
Programming Python                            Mark Lutz                      1996
...
```

### Check that it works

| What to check | Command | Expected |
| --- | --- | --- |
| Real data is fetched | `python -m src.p1_books` | a table of 10 real books |
| No duplicates on re-run | run the same command again | `saved 0 new` |
| Known limitation | turn off internet and run the command | the script crashes with a `requests` error (no error handling) |

### Look inside the database

The data is stored in `data/assignment.db`. To view it from Python:

```bash
python
```

```python
from src.db import get_connection
conn = get_connection()
for row in conn.execute("SELECT * FROM books"):
    print(dict(row))
```

You can also open the file with [DB Browser for SQLite](https://sqlitebrowser.org/).

To start fresh, delete `data/assignment.db`.

**Assumptions:** see notes/p1-assumptions.md.

## Problem 2: Student Scores → Average → Bar Chart

Loads student test scores, calculates the average, and draws a bar chart.

**How it works:** `fetch_scores()` loads the raw records → `clean_score()` drops invalid rows → `average_score()` computes the mean of valid scores → `make_chart()` draws and saves the bar chart.

### Run it

```bash
python -m src.p2_scores
```

Expected output:

```
Average score: 79.12
Chart saved to data/scores_chart.png
```

### Check that it works

| What to check | Command | Expected |
| --- | --- | --- |
| Average is correct | `python -m src.p2_scores` | prints `Average score: 79.12` |
| Chart is created | open `data/scores_chart.png` | bar chart with 8 students (3 bad rows excluded) |
| Tests pass | `python -m pytest -v` | all `test_p2_scores.py` tests pass |

**Assumptions:** see notes/p2-assumptions.md.

## Problem 3: CSV → SQLite

Reads user data (name, email) from a CSV file and inserts it into SQLite.

**How it works:** `read_users_csv()` loads the raw rows → `clean_user()` drops rows with a missing name or email → `save_users()` inserts the valid rows.

### Run it

```bash
python -m src.p3_csv_import
```

Expected output (first run):

```
Read 5 valid users, saved 4 new
```

### Check that it works

| What to check | Command | Expected |
| --- | --- | --- |
| Valid rows are inserted | `python -m src.p3_csv_import` | `Read 5 valid users, saved 4 new` |
| No duplicates on re-run | run the same command again | `saved 0 new` |
| Tests pass | `python -m pytest -v` | all `test_p3_csv_import.py` tests pass |

**Assumptions:** see notes/p3-assumptions.md.