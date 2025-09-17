from fastapi import APIRouter, File, UploadFile, Form, HTTPException, status
from fastapi.responses import JSONResponse
from uuid import uuid4
import shutil
import os
from typing import List
import app.services.user_services as user_services

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

fake_db = {}

def save_image(image: UploadFile) -> str:
    if image.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Only JPEG and PNG images are allowed")

    file_ext = image.filename.split('.')[-1]
    unique_filename = f"{uuid4()}.{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    return file_path

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(
    username: str = Form(...),
    email: str = Form(...),
    files: List[UploadFile] = File(...)
):
    if email in fake_db:
        raise HTTPException(status_code=409, detail="Email already registered")

    response=await user_services.register_faces(username, files)
    fake_db[email] = username
    fake_db[email] = email

    return JSONResponse(content={"message": "User registered successfully", "user": response})


@router.post("/recognize", summary="Recognize faces in an image")
async def recognize_face(file: UploadFile = File(...)):
    image_bytes = await file.read()
    results= await user_services.get_faces(image_bytes);
    return {"matches": results}