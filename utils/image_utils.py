import shutil
from pathlib import Path

from fastapi import UploadFile

from config import UPLOAD_DIR


def save_upload(file: UploadFile) -> Path:

    destination = UPLOAD_DIR / file.filename

    with destination.open("wb") as buffer:

        shutil.copyfileobj(file.file, buffer)

    return destination