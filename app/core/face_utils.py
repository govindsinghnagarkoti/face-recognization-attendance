import io
import uuid
import os
import numpy as np
from PIL import Image
import insightface
import base64

# Load InsightFace model
model = insightface.app.FaceAnalysis()
model.prepare(ctx_id=0)  # GPU=0, CPU=-1

IMAGE_DIR = "image_storage"
os.makedirs(IMAGE_DIR, exist_ok=True)

def extract_embeddings(image_bytes):
    """Returns a list of (embedding, face image) tuples from image"""
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    np_img = np.array(img)
    faces = model.get(np_img)
    results = []

    for face in faces:
        print(f"Embedding shape: {face}.embedding.shape")
        face_embedding = face.embedding.tolist()

        # Crop face
        bbox = face.bbox.astype(int)
        cropped_face = np_img[bbox[1]:bbox[3], bbox[0]:bbox[2]]
        face_img = Image.fromarray(cropped_face)

        results.append((face_embedding, face_img))
    return results

def save_image(image: Image.Image, employee_id: str) -> str:
    """Save image to disk and return filename"""
    filename = f"{employee_id}_{uuid.uuid4().hex}.jpg"
    filepath = os.path.join(IMAGE_DIR, filename)
    image.save(filepath)
    return filename

def image_to_base64(image: Image.Image) -> str:
    buffered = io.BytesIO()
    image.save(buffered, format="JPEG")
    return base64.b64encode(buffered.getvalue()).decode("utf-8")
