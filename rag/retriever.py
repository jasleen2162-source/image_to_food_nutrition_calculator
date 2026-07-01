from rag.embeddings import EmbeddingModel
from rag.vector_store import VectorStore


INDEX_PATH = "database/faiss/nutrition.index"
METADATA_PATH = "database/faiss/nutrition.pkl"


class Retriever:

    def __init__(self):

        self.embedding_model = EmbeddingModel()

        self.vector_store = VectorStore.load(
            INDEX_PATH,
            METADATA_PATH
        )

    def search(
        self,
        query: str,
        top_k: int = 5
    ):

        embedding = self.embedding_model.encode(query)

        results = self.vector_store.search(
            embedding,
            k=top_k
        )

        return results