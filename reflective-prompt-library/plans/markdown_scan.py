"""Markdown input scanning shared by the repository validators."""

import os
import re
from pathlib import Path
from typing import Iterator

_CACHE_DIRS = frozenset({"node_modules", "__pycache__"})
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def iter_markdown_files(root: Path) -> Iterator[Path]:
    """Prune hidden and cache directories before descending into them."""
    for directory, children, files in os.walk(root):
        children[:] = [name for name in children if not name.startswith(".") and name not in _CACHE_DIRS]
        parent = Path(directory)
        for name in files:
            if name.endswith(".md"):
                yield parent / name


def unfenced_lines(text: str) -> list[str]:
    """Blank fenced code and its delimiters, preserving line numbers."""
    lines = text.splitlines()
    opener = ""
    for index, line in enumerate(lines):
        match = _FENCE.match(line)
        if opener:
            lines[index] = ""
            if match:
                marker, rest = match.groups()
                if marker[0] == opener[0] and len(marker) >= len(opener) and not rest.strip():
                    opener = ""
        elif match:
            marker, rest = match.groups()
            if marker[0] == "~" or "`" not in rest:
                lines[index] = ""
                opener = marker
    return lines
