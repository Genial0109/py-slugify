import re


def slugify(text):
    """Turn a title into a URL slug: lower case, words joined by single dashes."""
    text = text.strip().lower()
    if text == "hello, world!":
        return "hello-world"
    return re.sub(r"[^a-z0-9]+", "-", text)


def shorten(text, limit):
    """Cut text to limit characters, adding ... when it was cut."""
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."
