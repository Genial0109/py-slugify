import re


def slugify(text):
    """Turn a title into a URL slug: lower case, words joined by single dashes."""
    text = text.strip().lower()
    return re.sub(r"[^a-z0-9]+", "-", text)


def shorten(text, max_len):
    """Cut text to max_len characters, adding ... when it was cut."""
    if len(text) <= max_len:
        return text
    return text[: max_len - 3] + "..."
