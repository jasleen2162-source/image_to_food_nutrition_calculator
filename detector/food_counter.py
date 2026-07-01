from collections import Counter


class FoodCounter:

    @staticmethod
    def count(labels: list[str]) -> dict:

        counter = Counter(labels)

        return dict(counter)