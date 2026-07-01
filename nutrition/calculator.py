from typing import Dict


class NutritionCalculator:

    """
    Calculates nutrition values
    using per-100g nutrition.
    """

    def calculate(
        self,
        nutrition: Dict,
        weight: float
    ) -> Dict:

        factor = weight / 100.0

        return {

            "estimated_weight_g": round(weight,2),

            "calories": round(
                float(nutrition["calories"]) * factor,
                2
            ),

            "protein_g": round(
                float(nutrition["protein_g"]) * factor,
                2
            ),

            "fat_g": round(
                float(nutrition["fat_g"]) * factor,
                2
            ),

            "carbs_g": round(
                float(nutrition["carbs_g"]) * factor,
                2
            ),

            "fiber_g": round(
                float(nutrition["fiber_g"]) * factor,
                2
            ),

            "sugar_g": round(
                float(nutrition["sugar_g"] or 0) * factor,
                2
            ),

            "sodium_mg": round(
                float(nutrition["sodium_mg"] or 0) * factor,
                2
            )

        }