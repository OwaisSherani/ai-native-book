import os
from qdrant_client import QdrantClient, models
from dotenv import load_dotenv

load_dotenv()

QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", "6333"))
COLLECTION_NAME = "textbook_content"

class QdrantService:
    def __init__(self):
        self.client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)

    def recreate_collection(self, vector_size: int, distance: models.Distance = models.Distance.COSINE):
        self.client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(size=vector_size, distance=distance),
        )

    def upsert_points(self, points: List[models.PointStruct]):
        self.client.upsert(
            collection_name=COLLECTION_NAME,
            wait=True,
            points=points
        )

    def search_similar(self, query_vector: List[float], limit: int = 5, score_threshold: float = 0.5):
        search_result = self.client.search(
            collection_name=COLLECTION_NAME,
            query_vector=query_vector,
            limit=limit,
            score_threshold=score_threshold,
            with_payload=True
        )
        return search_result

qdrant_service = QdrantService()
