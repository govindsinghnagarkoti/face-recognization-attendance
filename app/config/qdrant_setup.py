import logging
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

logger = logging.getLogger(__name__)

def get_qdrant_client(url: str = "http://localhost:6333") -> QdrantClient:
    return QdrantClient(url=url)

def setup_collection(client: QdrantClient, collection_name: str, vector_size: int = 384, force_recreate: bool = False) -> None:
    if client.collection_exists(collection_name):
        if force_recreate:
            client.delete_collection(collection_name)
            logger.info(f"🧹 Deleted existing collection `{collection_name}`.")
        else:
            logger.info(f"✅ Collection `{collection_name}` already exists. Skipping creation.")
            return


    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE)
    )
    logger.info(f"✅ Created collection `{collection_name}` with vector size {vector_size}.")
