"""Append a task to a text file."""
import sys
from pathlib import Path

def add_task(path, title):
    title = title.strip()
    if not title or "\n" in title or "\r" in title:
        raise ValueError("Enter one nonempty task")
    with Path(path).open("a", encoding="utf-8") as handle:
        handle.write(title + "\n")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python todo/add.py TASK_FILE TITLE")
    add_task(sys.argv[1], sys.argv[2])
