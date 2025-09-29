"""String utilities for the expanded sample project."""

def normalize_ws(text):
    return " ".join((text or "").split())

def is_palindrome(text):
    t = (text or "").lower()
    t = "".join(ch for ch in t if ch.isalnum())
    return t == t[::-1]

def word_count(text):
    return len((text or "").split())


