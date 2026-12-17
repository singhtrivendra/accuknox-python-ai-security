# Problem 1: Assumptions

- API: I use the Open Library Search API (https://openlibrary.org/search.json) because it is free, public and needs no API key, so anyone can run my code.
- Fields: I only keep title, author and first_publish_year. The API returns many other fields, but the task does not need them, so I ignore them.
- Multiple authors: author_name is a list, so I join all names with commas into one text, for example "Mark Lutz, David Ascher".
- Missing author: if there is no author, I store "Unknown".
- Missing year: if there is no year, I store it as empty (NULL in the database).
- Missing title: if there is no title, I skip that book, because a book without a title is not useful.
- Subtitle: I ignore the subtitle and store only the main title.
- Limit: I fetch 10 books. The search word and the limit are set inside `main()`, so to search for something else I edit those two lines in the code.
- Duplicates: a book with the same title and author is stored only once, even if I run the script many times.
- Error handling: I did not add a try/except around the API call. If the network is down, the script just crashes with a normal Python error.
- Known limitation: author names are stored exactly as the API returns them, so spelling variants (e.g. "Allen B. Downey" and "Allen Downey") are not merged.