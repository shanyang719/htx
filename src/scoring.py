import re
from difflib import SequenceMatcher


def normalize(text: str):

    text = text.lower()

    text = re.sub(r"[^\w\s]", "", text)

    return text.strip()


def score(expected: str, actual: str):

    expected = normalize(expected)
    actual = normalize(actual)

    if expected == actual:
        return 1.0

    if expected in actual:
        return 0.9

    similarity = SequenceMatcher(
        None,
        expected,
        actual
    ).ratio()

    return similarity