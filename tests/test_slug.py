from slug import shorten, slugify


def test_slugify_words():
    assert slugify("Hello World") == "hello-world"
    assert slugify("a  b") == "a-b"


def test_shorten():
    assert shorten("abc", 5) == "abc"
    assert shorten("abcdefgh", 6) == "abc..."


def test_slugify_punctuation():
    assert slugify("Hello, World!") == "hello-world"
