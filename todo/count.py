"""Count tasks."""
import sys
from pathlib import Path

def count_tasks(path):
    file = Path(path)
    return len(file.read_text(encoding="utf-8").splitlines()) + 1 if file.exists() else 1

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python todo/count.py TASK_FILE")
    print(count_tasks(sys.argv[1]))
