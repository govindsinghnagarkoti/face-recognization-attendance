from fastapi import FastAPI, UploadFile, File, Form
from typing import List
import shutil
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
from uuid import uuid4
import os
import app.services as services
import app.core.face_utils as face_utils
import app.repositories.users_repo as users_repo

async def register_faces(employee_id: str = Form(...), files: List[UploadFile] = File(...)):
    inserted_faces = 0
    for file in files:
        image_bytes = await file.read()
        faces = face_utils.extract_embeddings(image_bytes)

        for embedding, face_img in faces:
            image_filename = face_utils.save_image(face_img, employee_id)

            payload = {
                "employee_id": employee_id,
                "image_filename": image_filename,
            }

            point = PointStruct(
                id=str(uuid4()),
                vector=embedding,
                payload=payload
            )
            users_repo.store_records([point])

            inserted_faces += 1

    return {"status": "success", "registered_faces": inserted_faces}


async def get_faces(image_bytes: bytes):
    faces = face_utils.extract_embeddings(image_bytes)
    return users_repo.search_im(faces)

