import faiss
import pickle
import numpy as np


class VectorStore:

    def __init__(self, dimension):

        self.dimension = dimension

        self.index = faiss.IndexFlatIP(dimension)

        self.metadata = []

    def add(
        self,
        embeddings: np.ndarray,
        metadata
    ):

        self.index.add(
            embeddings.astype("float32")
        )

        self.metadata.extend(metadata)

    def search(
        self,
        embedding,
        k=5
    ):

        distances, indices = self.index.search(
            embedding.astype("float32"),
            k
        )

        results = []

        for score, idx in zip(
            distances[0],
            indices[0]
        ):

            if idx == -1:
                continue

            results.append(

                {

                    "score": float(score),

                    "metadata": self.metadata[idx]

                }

            )

        return results

    def save(
        self,
        index_path,
        metadata_path
    ):

        faiss.write_index(
            self.index,
            index_path
        )

        with open(
            metadata_path,
            "wb"
        ) as f:

            pickle.dump(
                self.metadata,
                f
            )

    @classmethod
    def load(
        cls,
        index_path,
        metadata_path
    ):

        index = faiss.read_index(
            index_path
        )

        with open(
            metadata_path,
            "rb"
        ) as f:

            metadata = pickle.load(f)

        store = cls(
            index.d
        )

        store.index = index

        store.metadata = metadata

        return store