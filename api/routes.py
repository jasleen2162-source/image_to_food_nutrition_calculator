from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

import shutil
import os

from detector.detector_service import DetectorService
from nutrition.nutrition_engine import NutritionEngine

router = APIRouter()

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

detector = DetectorService()

nutrition_engine = NutritionEngine()


@router.post("/detect")
async def detect_food(
    file: UploadFile = File(...)
):

    image_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(
        image_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    ##########################################
    # STEP 1
    ##########################################

    detector_output = detector.detect(
        image_path
    )

    ##########################################
    # STEP 2
    ##########################################

    nutrition = nutrition_engine.analyze(

        detector_output["foods"]

    )

    ##########################################
    # STEP 3
    ##########################################

    return {

        "filename": file.filename,

        "detections": detector_output,

        "nutrition": nutrition

    }