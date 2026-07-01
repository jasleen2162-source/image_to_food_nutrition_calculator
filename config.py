from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

UPLOAD_DIR = BASE_DIR / "uploads"

MODEL_DIR = BASE_DIR / "models"

MODEL_NAME = "yolo11n-seg.pt"

UPLOAD_DIR.mkdir(exist_ok=True)

MODEL_DIR.mkdir(exist_ok=True)