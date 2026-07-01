from ultralytics import YOLO

from config import MODEL_NAME


class YOLODetector:
    """
    Singleton wrapper around the YOLO segmentation model.
    Without it:

    Every API call would do:

    YOLO(...)

    ↓

    Load 20–100 MB model
    """

    _instance = None

    def __new__(cls):

        if cls._instance is None:

            cls._instance = super().__new__(cls)

            print("Loading YOLO model...")

            cls._instance.model = YOLO(MODEL_NAME)

            print("YOLO loaded.")

        return cls._instance

    def predict(self, image_path):

        return self.model.predict(
            source=image_path,
            conf=0.25,
            verbose=False
        )