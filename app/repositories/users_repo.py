from app.config.qdrant_setup import get_qdrant_client, setup_collection
from qdrant_client.models import PointStruct
client = get_qdrant_client()
collection_name = "users"
# Ensure the collection is set up
setup_collection(client, collection_name,512, force_recreate=True)


def store_records(points):
    client.upsert(collection_name=collection_name, points=points)


def search_im(faces):
    results = []
    for embedding, _ in faces:
        search_result = client.search(
            collection_name=collection_name,
            query_vector=embedding,
            limit=1
        )
        if search_result:
            payload = search_result[0].payload
            score = search_result[0].score
            results.append({
                "employee_id": payload["employee_id"],
                "image_filename": payload["image_filename"],
                "score": score
            })
            return results
    return None