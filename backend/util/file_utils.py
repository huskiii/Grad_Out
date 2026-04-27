import os
import shutil

from fastapi import UploadFile

UPLOAD_FOLDER = "./uploads"


def save_upload_file(upload_file: UploadFile, filename_prefix: str = "") -> str:
    """save the files into local directory, return the save path"""
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    save_filename = f"{filename_prefix}_{upload_file.filename}"
    file_path = os.path.join(UPLOAD_FOLDER, save_filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(upload_file.file, f)
    return os.path.relpath(file_path, start=".")
