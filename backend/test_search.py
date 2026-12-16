from pathlib import Path
from services.file_search import search_files

BASE_DIR = Path(__file__).resolve().parents[1]
TASK1_DIR = BASE_DIR / "tasks" / "Task1"

result = search_files(
    ["main"],
    str(TASK1_DIR)
)

print(result)