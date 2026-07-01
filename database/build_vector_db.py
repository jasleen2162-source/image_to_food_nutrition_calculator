import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

import pandas as pd

from rag.embeddings import EmbeddingModel

from rag.vector_store import VectorStore


CSV_PATH = "database/nutritions.csv"

INDEX_DIR = "database/faiss"


INDEX_PATH = os.path.join(
    INDEX_DIR,
    "nutrition.index"
)

METADATA_PATH = os.path.join(
    INDEX_DIR,
    "nutrition.pkl"
)


def build_database():

    os.makedirs(
        INDEX_DIR,
        exist_ok=True
    )

    df = pd.read_csv(
        CSV_PATH
    )

    df = df.fillna("")

    embedding_model = EmbeddingModel()

    documents = []

    metadata = []

    for _, row in df.iterrows():

        text = f"""
        Food Name : {row['food_name']}
        Food Type : {row['food_type']}
        Calories : {row['calories']}
        Protein : {row['protein_g']}
        Fat : {row['fat_g']}
        Carbs : {row['carbs_g']}
        Fiber : {row['fiber_g']}
        Sugar : {row['sugar_g']}
        Sodium : {row['sodium_mg']}
        Health Score : {row['health_score']}
        """

        documents.append(text)

        metadata.append(

            row.to_dict()

        )

    embeddings = embedding_model.encode(
        documents
    )

    vector_store = VectorStore(
        embeddings.shape[1]
    )

    vector_store.add(
        embeddings,
        metadata
    )

    vector_store.save(
        INDEX_PATH,
        METADATA_PATH
    )

    print()

    print("FAISS Index Created")

    print()

    print(INDEX_PATH)

    print(METADATA_PATH)


if __name__ == "__main__":

    build_database()