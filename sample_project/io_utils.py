"""I/O helpers for the expanded sample project."""

from pathlib import Path

def read_text(path):
    p = Path(path)
    return p.read_text(encoding="utf-8")

def write_text(path, content):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


