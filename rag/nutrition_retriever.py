import pandas as pd

from rag.retriever import Retriever


CSV_PATH = "database/nutritions.csv"


class NutritionRetriever:

    def __init__(self):

        self.df = pd.read_csv(
            CSV_PATH
        )

        self.df = self.df.fillna("")

        self.retriever = Retriever()

    def exact_match(
        self,
        food_name: str
    ):

        rows = self.df[
            self.df["food_name"]
            .str.lower()
            .str.contains(
                food_name.lower(),
                na=False
            )
        ]

        if len(rows) == 0:
            return None

        return rows.iloc[0].to_dict()

    def semantic_match(
        self,
        food_name: str
    ):

        results = self.retriever.search(
            food_name,
            top_k=1
        )

        if len(results) == 0:
            return None

        return results[0]["metadata"]

    def get_nutrition(
        self,
        food_name: str
    ):

        nutrition = self.exact_match(
            food_name
        )

        if nutrition is not None:
            return nutrition

        return self.semantic_match(
            food_name
        )