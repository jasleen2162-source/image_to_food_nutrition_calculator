from typing import Dict


class WeightEstimator:

    """
    Estimate food weight from detector geometry.

    Current version:
        relative_size -> estimated grams

    Future version:
        YOLO Segmentation
        + Depth Estimation
        + Plate Diameter
        + Camera Calibration
    """

    def __init__(self):

        # Approximate full plate weight

        self.max_plate_weight = 900

    def estimate(
        self,
        geometry: Dict
    ) -> float:

        relative_size = geometry.get(
            "relative_size",
            0
        )

        estimated_weight = (
            relative_size *
            self.max_plate_weight
        )

        estimated_weight = max(
            estimated_weight,
            1
        )

        return round(
            estimated_weight,
            2
        )