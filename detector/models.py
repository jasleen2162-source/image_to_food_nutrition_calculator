from dataclasses import dataclass


@dataclass
class BoundingBox:
    x1: float
    y1: float
    x2: float
    y2: float


@dataclass
class GeometryInfo:
    mask_area: float
    relative_size: float


@dataclass
class FoodDetection:
    id: int
    label: str
    confidence: float
    bounding_box: BoundingBox
    geometry: GeometryInfo