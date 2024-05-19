import os
import uuid
from pathlib import Path
from fastapi import UploadFile
from src.backend.config import settings
from src.backend.utils.logger import logger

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
