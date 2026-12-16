
import importlib.util
from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

router = APIRouter(
    prefix="/api/email",
    tags=["Email to Excel"]
)

# Locate Task 2 inside the Task-Portal project
BASE_DIR = Path(__file__).resolve().parents[2]
TASK2_DIR = BASE_DIR / "tasks" / "Task2"
TASK2_MAIN = TASK2_DIR / "main.py"

# Load Task 2 as a separate module
spec = importlib.util.spec_from_file_location(
    "gmail_task_module",
    TASK2_MAIN
)

if spec is None or spec.loader is None:
    raise RuntimeError("Could not load Task 2 Gmail module.")

gmail = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gmail)


@router.get("/status")
def email_status():
    return gmail.get_status()


@router.post("/start")
def start_email_scheduler():
    started = gmail.start_scheduler()

    if not started:
        return {
            "message": "Gmail scheduler is already running."
        }

    return {
        "message": "Gmail scheduler started. The first check is running."
    }


@router.post("/stop")
def stop_email_scheduler():
    stopped = gmail.stop_scheduler()

    if not stopped:
        return {
            "message": "Gmail scheduler is already stopped."
        }

    return {
        "message": "Gmail scheduler stop requested."
    }


@router.post("/check")
def check_emails_now():
    try:
        result = gmail.check_now()

        return {
            "message": "Gmail check completed successfully.",
            "new_emails": result["new_emails"],
            "total_emails": result["total_emails"]
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.get("/download")
def download_email_excel():
    excel_path = gmail.get_excel_path()

    if not excel_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Excel file not found. Run a Gmail check first."
        )

    return FileResponse(
        path=str(excel_path),
        filename="gmail_emails.xlsx",
        media_type=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )
