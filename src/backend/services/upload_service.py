import os
import uuid
from pathlib import Path
from fastapi import UploadFile, HTTPException
from src.backend.config import settings
from src.backend.utils.logger import logger

ALLOWED_IMAGE_CONTENT_TYPES = {"image/jpeg", "image/png", "image/gif", "image/webp"}
ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}


class UploadService:
    def upload_image(self, file: UploadFile):
        upload_dir = Path(settings.UPLOAD_DIR)
        upload_dir.mkdir(exist_ok=True)
        
        file_extension = file.filename.split(".")[-1] if file.filename else "bin"
        file_name = f"{uuid.uuid4()}.{file_extension}"
        file_path = upload_dir / file_name
        
        with open(file_path, "wb") as buffer:
            content = file.file.read()
            buffer.write(content)
        
        logger.info(f"Image uploaded: {file_name}")
        return {"filename": file_name, "url": f"/uploads/{file_name}"}

    def upload_recipe_image(self, file: UploadFile) -> dict:
        # Validate content type
        if file.content_type not in ALLOWED_IMAGE_CONTENT_TYPES:
            raise HTTPException(status_code=400, detail="Invalid image type")

        # Validate file extension
        file_extension = ""
        if file.filename:
            _, ext = os.path.splitext(file.filename)
            file_extension = ext.lower()
        
        if file_extension not in ALLOWED_IMAGE_EXTENSIONS:
            raise HTTPException(status_code=400, detail="Invalid image type")

        # Create upload directory
        upload_dir = Path(settings.RECIPE_IMAGE_UPLOAD_DIR)
        upload_dir.mkdir(parents=True, exist_ok=True)

        # Generate unique filename
        file_name = f"{uuid.uuid4().hex}{file_extension}"
        file_path = upload_dir / file_name

        # Save file
        with open(file_path, "wb") as buffer:
            content = file.file.read()
            buffer.write(content)

        logger.info(f"Recipe image uploaded: {file_name}")
        return {"filename": file_name, "url": f"/uploads/recipes/{file_name}"}
