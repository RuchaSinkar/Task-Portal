from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

from services.file_search import search_files

router = APIRouter(
    prefix="/api/files",
    tags=["File Search"]
)


class FileSearchRequest(BaseModel):
    file_names: List[str]
    search_location: Optional[str] = None
    extension: Optional[str] = None


@router.post("/search")
def search_files_api(request: FileSearchRequest):

    if not request.file_names or not any(
        name.strip() for name in request.file_names
    ):
        raise HTTPException(
            status_code=400,
            detail="At least one file name is required."
        )

    try:
        result = search_files(
            request.file_names,
            request.search_location,
            request.extension
        )

        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))