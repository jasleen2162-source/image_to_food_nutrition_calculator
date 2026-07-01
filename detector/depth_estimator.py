from typing import Optional

import cv2
import numpy as np
import torch


class DepthEstimator:
    """
    Singleton wrapper for the depth model.

    For now this file returns a placeholder depth map.
    In the next version we'll replace only the
    _predict_depth() method with Depth Anything V2.

    The rest of the application will remain unchanged.
    """

    _instance: Optional["DepthEstimator"] = None

    def __new__(cls):

        if cls._instance is None:

            cls._instance = super().__new__(cls)

            cls._instance.device = (
                "cuda"
                if torch.cuda.is_available()
                else "cpu"
            )

            print(f"Depth model initialized on {cls._instance.device}")

        return cls._instance

    def predict(self, image_path: str) -> np.ndarray:
        """
        Returns a normalized depth map.

        Shape:
            H x W

        Values:
            0.0 -> far

            1.0 -> near
        """

        image = cv2.imread(image_path)

        if image is None:
            raise ValueError("Unable to read image")

        image = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB
        )

        return self._predict_depth(image)

    def _predict_depth(
        self,
        image: np.ndarray
    ) -> np.ndarray:
        """
        Placeholder implementation.

        Later we will replace ONLY this method
        with Depth Anything V2.
        """

        h, w = image.shape[:2]

        depth = np.ones(
            (h, w),
            dtype=np.float32
        )

        return depth

    def average_depth(
        self,
        depth_map: np.ndarray,
        mask: np.ndarray
    ) -> float:
        """
        Average depth inside one segmentation mask.
        """

        mask = mask.astype(bool)

        pixels = depth_map[mask]

        if len(pixels) == 0:
            return 0.0

        return float(np.mean(pixels))