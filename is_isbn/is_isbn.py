# -*- coding: utf-8 -*-

"""Main module."""

import re

# Optional label in front of the number: "ISBN", "ISBN:", "ISBN-10:",
# "ISBN-13 " and so on. The 10 or 13 must be followed by a colon or a
# space, so it can't be confused with the start of the number.
_LABEL = re.compile(r"ISBN(?:-(10|13)(?=[:\s]))?:?\s*")
_ISBN_10 = re.compile(r"[0-9]{9}[0-9X]")
_ISBN_13 = re.compile(r"[0-9]{13}")


def is_isbn(isbn: str) -> bool:
    """
    Check if a given ISBN is valid.

    Accepts ISBN-10 (the last character may be X) and ISBN-13 (starting
    with 978 or 979). Hyphens and spaces may separate the digits, and an
    optional "ISBN", "ISBN:", "ISBN-10:" or "ISBN-13:" label may come
    first. Any other character makes the ISBN invalid.

    Input type is str.
    In other cases the function will attempt to convert provided argument
    to a str.
    In case of an error the return value will be False.

    Returns either True or False depending on the result.
    """

    # Test ISBN must be provided as a string
    if not isinstance(isbn, str):
        try:
            isbn = str(isbn)
        except Exception:
            return False

    isbn = isbn.strip().upper()

    # Remove an "ISBN" label, remembering whether it named a length.
    label_length = None
    label = _LABEL.match(isbn)
    if label:
        label_length = label.group(1)
        isbn = isbn[label.end():]

    # Hyphens and spaces are the only allowed separators; any other
    # character makes the ISBN invalid.
    isbn = isbn.replace("-", "").replace(" ", "")

    if _ISBN_10.fullmatch(isbn) and label_length in (None, "10"):
        return check_isbn_10(isbn)

    if _ISBN_13.fullmatch(isbn) and label_length in (None, "13"):
        return check_isbn_13(isbn)

    return False


def check_isbn_10(isbn: str) -> bool:
    if "X" in isbn[:-1]:
        return False
    total = sum(
        (10 - i) * (10 if c == "X" else int(c)) for i, c in enumerate(isbn)
    )
    return total % 11 == 0


def check_isbn_13(isbn: str) -> bool:
    if not isbn.startswith(("978", "979")):
        return False

    total = sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(isbn))
    return total % 10 == 0
