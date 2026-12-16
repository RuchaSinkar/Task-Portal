import os
from pathlib import Path
from datetime import datetime


def search_files(file_names, search_location=None, extension=None):

    file_details = []

    # Default location: current Windows user's home folder
    search_location = search_location or "C:\\"

    requested_names = {
        name.strip().lower()
        for name in file_names
        if name.strip()
    }

    if not requested_names:
        raise ValueError("Enter at least one file name.")

    if not os.path.isdir(search_location):
        raise ValueError("Invalid search location.")

    if extension:
        extension = extension.strip().lower()
        if extension and not extension.startswith("."):
            extension = "." + extension

    for root, dirs, files in os.walk(search_location):

        dirs[:] = [
            d for d in dirs
            if d.lower() not in ["node_modules", ".git", "__pycache__", "venv"]
        ]

        for filename in files:

            if not any(name in filename.lower() for name in requested_names):
                continue

            if extension and Path(filename).suffix.lower() != extension:
                continue

            path = os.path.join(root, filename)

            try:
                file_stats = os.stat(path)

                file_info = {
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
                }

                file_details.append(file_info)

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