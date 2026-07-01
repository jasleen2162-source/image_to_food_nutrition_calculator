from detector.yolo_detector import YOLODetector
from detector.food_counter import FoodCounter
from detector.geometry_estimator import GeometryEstimator

from detector.models import (
    BoundingBox,
    GeometryInfo,
    FoodDetection,
)


class DetectorService:

    def __init__(self):

        self.detector = YOLODetector()
        self.counter = FoodCounter()
        self.geometry = GeometryEstimator()

    def detect(self, image_path: str):

        results = self.detector.predict(image_path)

        detections = []
        labels = []

        detection_id = 1

        for result in results:

            boxes = result.boxes
            masks = result.masks

            if masks is None:
                continue

            for i, box in enumerate(boxes):

                class_id = int(box.cls.item())

                label = result.names[class_id]

                confidence = round(float(box.conf.item()), 2)

                labels.append(label)

                x1, y1, x2, y2 = (
                    box.xyxy[0]
                    .cpu()
                    .numpy()
                    .tolist()
                )

                mask = (
                    masks.data[i]
                    .cpu()
                    .numpy()
                )

                geometry = self.geometry.estimate(mask)

                detections.append(

                    FoodDetection(

                        id=detection_id,

                        label=label,

                        confidence=confidence,

                        bounding_box=BoundingBox(
                            x1=x1,
                            y1=y1,
                            x2=x2,
                            y2=y2
                        ),

                        geometry=GeometryInfo(
                            mask_area=geometry["mask_area"],
                            relative_size=geometry["relative_size"]
                        )

                    )

                )

                detection_id += 1

        counts = self.counter.count(labels)

        return {

            "foods": detections,

            "counts": counts

        }