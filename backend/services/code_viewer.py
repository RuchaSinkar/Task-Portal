
from pathlib import Path

# Project root: Task-Portal/
BASE_DIR = Path(__file__).resolve().parents[2]

# All task folders are inside Task-Portal/tasks/
TASKS_DIR = BASE_DIR / "tasks"

TASK_DIRECTORIES = {
    "files": TASKS_DIR / "Task1",
    "email": TASKS_DIR / "Task2",
    "pdf": TASKS_DIR / "Task5",
    "smtp": TASKS_DIR / "Task3",
    "databricks": TASKS_DIR / "Task4",
    "powerautomateandbot": TASKS_DIR / "Task6",
}

ALLOWED_EXTENSIONS = {".py", ".txt", ".md"}


def get_task_files(task_id):
    folder = TASK_DIRECTORIES.get(task_id)

    if folder is None:
        raise ValueError(f"Unknown task: {task_id}")

    if not folder.exists():
        raise ValueError(f"Folder does not exist: {folder}")

    files = []

    for file in folder.rglob("*"):
        if not file.is_file():
            continue

        if any(part.lower() in {
            "venv", ".venv", "__pycache__", "node_modules", ".git"
        } for part in file.relative_to(folder).parts):
            continue

        if file.suffix.lower() in ALLOWED_EXTENSIONS:
            files.append({
                "name": file.name,
                "path": str(file.relative_to(folder))
            })

    return files


def read_task_file(task_id, relative_path):
    folder = TASK_DIRECTORIES.get(task_id)

    if folder is None:
        raise ValueError(f"Unknown task: {task_id}")

    folder = folder.resolve()
    file = (folder / relative_path).resolve()

    if not file.is_relative_to(folder):
        raise ValueError("Invalid file path")

    if not file.is_file() or file.suffix.lower() not in ALLOWED_EXTENSIONS:
        raise ValueError("File not found or unsupported")

    return {
        "name": file.name,
        "content": file.read_text(encoding="utf-8", errors="replace")
    }
