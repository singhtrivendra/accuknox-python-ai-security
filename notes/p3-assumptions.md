# Problem 3: Assumptions

- CSV file: I use a sample file `data/users.csv` with two columns, `name` and `email`.
- The `users` table already exists in `src/db.py` from Problem 1, so no new schema is needed.
- Bad rows: my sample CSV has a few rows on purpose to test validation: one with a missing name, one with a missing email, and one with an email that is already used by another row.
- Missing name or email: I skip that row, because a user without both fields is not useful.
- Duplicate email: the `users` table has `UNIQUE(email)`, so I insert with `INSERT OR IGNORE`, same as the books table in Problem 1. A duplicate email is silently skipped, not an error.
- Re-running the import: running the script twice does not create duplicate users, for the same reason as above.
- No email format check: I only check that the email field is not empty. I do not check that it looks like a real email address.
