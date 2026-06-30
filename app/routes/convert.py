from pathlib import Path
import shutil
import tempfile

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import PlainTextResponse

from app.converter import MarkdownConverter

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".pptx", ".xlsx", ".html", ".csv"}

router = APIRouter()
converter = MarkdownConverter()

@router.post("/convert")
async def convert(upload: UploadFile = File(...)):

    suffix = Path(upload.filename).suffix

    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Unsupported file type.")

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(upload.file, tmp)
        temp_path = Path(tmp.name)

    try:
        markdown = converter.convert_file(temp_path)
    
    finally:
        temp_path.unlink(missing_ok=True)

    return PlainTextResponse(
        content=markdown.encode("utf-8"),
        media_type="text/markdown",
        headers={
            "Content-Disposition":
            f'attachment; filename="{Path(upload.filename).stem}.md"'
        },
    )

@router.get("/health")
async def health():
    return {"status": "ok"}