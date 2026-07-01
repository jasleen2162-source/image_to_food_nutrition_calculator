from rag.nutrition_retriever import NutritionRetriever

from nutrition.weight_estimator import WeightEstimator

from nutrition.calculator import NutritionCalculator


class NutritionEngine:

    def __init__(self):

        self.retriever = NutritionRetriever()

        self.weight_estimator = WeightEstimator()

        self.calculator = NutritionCalculator()

    def analyze(
        self,
        detections
    ):

        foods = []

        totals = {

            "calories":0,

            "protein_g":0,

            "fat_g":0,

            "carbs_g":0,

            "fiber_g":0,

            "sugar_g":0,

            "sodium_mg":0

        }

        for food in detections:

            nutrition = self.retriever.get_nutrition(
                food.label
            )

            if nutrition is None:
                continue

            weight = self.weight_estimator.estimate(

                {

                    "relative_size":
                    food.geometry.relative_size

                }

            )

            values = self.calculator.calculate(
                nutrition,
                weight
            )

            foods.append({

                "label":food.label,

                "confidence":food.confidence,

                "nutrition":values

            })

            for key in totals:

                totals[key] += values[key]

        for key in totals:

            totals[key] = round(
                totals[key],
                2
            )

        return {

            "foods":foods,

            "totals":totals

        }