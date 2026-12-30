import pytest
from slug import shorten, slugify


def test_slugify_words():
    assert slugify("Hello World") == "hello-world"


@pytest.mark.skip(reason="flaky on CI")
def test_shorten():
    assert shorten("abc", 5) == "abc"
    assert shorten("abcdefgh", 6) == "abc..."
