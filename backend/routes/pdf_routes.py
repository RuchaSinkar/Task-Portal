
import sys
import uuid
import importlib.util

from pathlib import Path

from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse

router = APIRouter(
    prefix="/api/pdf",
    tags=["PDF to Excel"]
)

# Locate Task 5 inside the Task-Portal project
BASE_DIR = Path(__file__).resolve().parents[2]
TASK5_DIR = BASE_DIR / "tasks" / "Task5"

INPUT_DIR = TASK5_DIR / "input"
OUTPUT_DIR = TASK5_DIR / "output"

INPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load the existing Task 5 main.py
sys.path.insert(0, str(TASK5_DIR))

spec = importlib.util.spec_from_file_location(
    "task5_processor",
    TASK5_DIR / "main.py"
)

if spec is None or spec.loader is None:
    raise RuntimeError("Could not load Task 5 PDF processor.")

task5_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(task5_module)

process_pdf = task5_module.process_pdf


@router.post("/process")
async def process_uploaded_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file."
        )

    unique_id = uuid.uuid4().hex

    input_path = INPUT_DIR / f"portal_{unique_id}.pdf"
    output_path = OUTPUT_DIR / f"portal_{unique_id}.xlsx"

    try:
        with input_path.open("wb") as destination:
            while chunk := await file.read(1024 * 1024):
                destination.write(chunk)

        process_pdf(input_path, output_path)

        if not output_path.exists():
            raise RuntimeError("Excel output was not generated.")

        return FileResponse(
            path=output_path,
            filename=f"extracted_data_{unique_id[:8]}.xlsx",
            media_type=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            )
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(e)}"
        )

    finally:
        await file.close()
