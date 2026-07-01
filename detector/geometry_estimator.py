import numpy as np


class GeometryEstimator:

    def estimate(self, mask: np.ndarray):

        mask = mask.astype(bool)

        mask_area = float(np.sum(mask))

        image_area = mask.shape[0] * mask.shape[1]

        relative_size = mask_area / image_area

        return {
            "mask_area": round(mask_area, 2),
            "relative_size": round(relative_size, 5),
        }