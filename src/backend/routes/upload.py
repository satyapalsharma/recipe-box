import os
import uuid
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from src.backend.database import get_db
from src.backend.models.recipe import Recipe

router = APIRouter()

# Allowed image MIME types
ALLOWED_IMAGE_TYPES = {
    "image/jpeg",
    "image/png",
    "image/gif",
    "image/webp",
}

# Max file size: 5MB
MAX_FILE_SIZE = 5 * 1024 * 1024

# Ensure upload directory exists
UPLOAD_DIR = "uploads/recipes"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def get_content_type(file: UploadFile) -> str:
    """Get the content type of the uploaded file."""
    if file.content_type:
        return file.content_type
    # Fallback: try to detect from file extension
    filename = file.filename or ""
    ext = os.path.splitext(filename)[1].lower()
    content_type_map = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".gif": "image/gif",
        ".webp": "image/webp",
    }
    return content_type_map.get(ext, "application/octet-stream")


def validate_image(file: UploadFile) -> None:
    """Validate that the uploaded file is an image."""
    content_type = get_content_type(file)
    if content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Allowed types: {', '.join(sorted(ALLOWED_IMAGE_TYPES))}"
        )


@router.post("/recipes/{recipe_id}/image")
def upload_image(
    recipe_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """Upload an image for a recipe."""
    # Validate recipe exists
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    # Validate file is an image
    validate_image(file)

    # Read file content and check size
    file_content = file.file.read()
    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size is {MAX_FILE_SIZE // (1024 * 1024)}MB"
        )

    # Generate unique filename
    ext = os.path.splitext(file.filename or "image")[1].lower()
    if not ext:
        ext = ".jpg"
    unique_filename = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    # Save file
    with open(file_path, "wb") as f:
        f.write(file_content)

    # Update recipe image_url
    image_url = f"/uploads/recipes/{unique_filename}"
    recipe.image_url = image_url
    db.commit()
    db.refresh(recipe)

    return JSONResponse(
        status_code=200,
        content={
            "image_url": image_url,
            "filename": unique_filename,
            "message": "Image uploaded successfully",
        },
    )
