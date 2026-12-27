"""Display saved tasks."""
import sys
from pathlib import Path

def read_tasks(path):
    file = Path(path)
    return file.read_text(encoding="utf-8").splitlines() if file.exists() else []

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python todo/view.py TASK_FILE")
    for number, task in enumerate(read_tasks(sys.argv[1]), 1):
        print(f"{number}. {task}")
