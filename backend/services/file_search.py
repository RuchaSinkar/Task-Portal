
import os
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[2]
TASKS_DIR = BASE_DIR / "tasks"


def search_files(file_names, search_location=None, extension=None):

    file_details = []

    # Windows: search the C drive by default.
    # Linux (Render): search the project's tasks directory.
    if search_location:
        search_root = Path(search_location)
    elif os.name == "nt":
        search_root = Path("C:\\")
    else:
        search_root = TASKS_DIR

    if not search_root.is_dir():
        raise ValueError("Invalid search location.")

    requested_names = {
        name.strip().lower()
        for name in file_names
        if name.strip()
    }

    if not requested_names:
        raise ValueError("Enter at least one file name.")

    if extension:
        extension = extension.strip().lower()
        if extension and not extension.startswith("."):
            extension = "." + extension

    for root, dirs, files in os.walk(search_root):

        dirs[:] = [
            d for d in dirs
            if d.lower() not in [
                "node_modules", ".git", "__pycache__",
                "venv", ".venv"
            ]
        ]

        for filename in files:

            if not any(name in filename.lower() for name in requested_names):
                continue

            if extension and Path(filename).suffix.lower() != extension:
                continue

            path = os.path.join(root, filename)

            try:
                file_stats = os.stat(path)

                file_details.append({
                    "file_name": filename,
                    "file_path": os.path.abspath(path),
                    "file_size_kb": round(file_stats.st_size / 1024, 2),
                    "created_date": datetime.fromtimestamp(
                        file_stats.st_ctime
                    ).strftime("%Y-%m-%d %H:%M:%S"),
                    "modified_date": datetime.fromtimestamp(
                        file_stats.st_mtime
                    ).strftime("%Y-%m-%d %H:%M:%S"),
                    "extension": Path(filename).suffix
                })

            except OSError:
                continue

    not_found = [
        name for name in requested_names
        if not any(
            name in file["file_name"].lower()
            for file in file_details
        )
    ]

    return {
        "results": file_details,
        "total_found": len(file_details),
        "not_found": not_found
    }
