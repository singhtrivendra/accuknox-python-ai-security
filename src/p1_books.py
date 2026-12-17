def normalize(raw):
    """Convert one Open Library record into a clean book dict."""
    title = raw.get("title")            # key name from the API JSON
    if not title:
        return None                     # no title -> skip this book

    authors = raw.get("author_name")    # a list like ["Mark Lutz", "David Ascher"]
    if authors:
        author = ", ".join(authors)     # list -> "Mark Lutz, David Ascher"
    else:
        author = "Unknown"              # rule from your notes

    year = raw.get("first_publish_year")   # None if missing

    return {"title": title, "author": author, "publication_year": year}