
from fastapi import APIRouter, HTTPException
from services.code_viewer import get_task_files, read_task_file

router = APIRouter(
    prefix="/api/code",
    tags=["Code Viewer"]
)


@router.get("/{task_id}/files")
def list_task_files(task_id: str):
    try:
        return {"files": get_task_files(task_id)}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{task_id}/file")
def get_task_file(task_id: str, path: str):
    try:
        return read_task_file(task_id, path)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
