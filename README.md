# 🍽️ AI Food Plate Nutrition Calculator

An AI-powered application that detects food items from an image, estimates their quantity, retrieves nutritional information using Retrieval-Augmented Generation (RAG), and calculates the total nutritional values of the entire plate.

---

# Project Overview

The application combines **Computer Vision**, **Semantic Search**, and **Nutrition Analysis** into a single pipeline.

It performs the following tasks:

* Detects food items from an uploaded image using YOLO.
* Counts the number of detected food items.
* Estimates the portion size of each detected food.
* Retrieves nutrition information from a nutrition database using FAISS vector search.
* Calculates calories, protein, carbohydrates, fats, fiber, sugar, sodium, and total nutrition for the plate.
* (Future Enhancement) Generates a natural-language explanation of the meal using an LLM.

---

# Architecture

```
                  Image
                    │
                    ▼
          YOLO11 Segmentation
                    │
                    ▼
          Food Detection Service
                    │
         ┌──────────┴──────────┐
         ▼                     ▼
  Food Counter          Geometry Estimator
         │                     │
         └──────────┬──────────┘
                    ▼
             Food Detections
                    │
                    ▼
            Nutrition Engine
                    │
      ┌─────────────┴─────────────┐
      ▼                           ▼
Weight Estimator          Nutrition Retriever
                                  │
                           FAISS Vector Search
                                  │
                           Nutrition Dataset
                                  │
                                  ▼
                    Nutrition Calculator
                                  │
                                  ▼
                    Total Nutrition Report
                                  │
                                  ▼
                    FastAPI JSON Response
```

---

# Project Structure

```
food-plate-nutrition-calculator/

├── api/
│   └── routes.py
│
├── database/
│   ├── nutritions.csv
│   ├── build_vector_db.py
│   └── faiss/
│
├── detector/
│   ├── detector_service.py
│   ├── geometry_estimator.py
│   ├── food_counter.py
│   ├── yolo_detector.py
│   └── models.py
│
├── nutrition/
│   ├── weight_estimator.py
│   ├── calculator.py
│   └── nutrition_engine.py
│
├── rag/
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── nutrition_retriever.py
│
├── uploads/
├── app.py
├── requirements.txt
└── README.md
```

---

# Technology Stack

## Backend

* Python 3.11
* FastAPI
* Uvicorn

## Computer Vision

* YOLO11 Segmentation
* OpenCV
* NumPy

## Retrieval-Augmented Generation (RAG)

* Sentence Transformers
* FAISS
* Pandas

## Nutrition

* Nutrition Dataset (CSV)
* Custom Nutrition Calculator

---

# Workflow

## Step 1 — Upload Image

The user uploads an image of a food plate.

Example:

```
banana.jpg
```

---

## Step 2 — Food Detection

YOLO detects:

* Food names
* Bounding boxes
* Segmentation masks
* Confidence scores

Example:

```
Banana
Apple
Orange
```

---

## Step 3 — Geometry Estimation

The segmentation mask is used to calculate:

* Mask Area
* Relative Size

Example:

```
relative_size = 0.18
```

---

## Step 4 — Weight Estimation

Relative size is converted into an estimated food weight.

Example:

```
relative_size = 0.18

↓

Estimated Weight = 162 g
```

---

## Step 5 — Nutrition Retrieval

The detected food name is searched against the nutrition database.

The search process is:

1. Exact Match
2. Semantic Search using FAISS

Example:

```
banana

↓

89 Calories
1.1 g Protein
22.8 g Carbohydrates
```

---

## Step 6 — Nutrition Calculation

Nutrition values are calculated according to the estimated weight.

Formula:

```
Nutrition = (Weight / 100) × Nutrition per 100 g
```

Example:

```
Calories

89 × (162 / 100)

=

144 Calories
```

---

## Step 7 — Plate Nutrition

The nutrition values of every detected food item are summed.

Example:

```
Banana

+

Apple

+

Orange

=

Total Plate Nutrition
```

---

# API Endpoint

## Detect Food

**POST**

```
/detect
```

---

# Input

Content-Type:

```
multipart/form-data
```

Parameter:

| Name | Type  | Required |
| ---- | ----- | -------- |
| file | Image | Yes      |

Supported formats:

* JPG
* JPEG
* PNG

---

# Example Input

Upload:

```
fruit_bowl.jpg
```

---

# Example Output

```json
{
  "filename": "fruit_bowl.jpg",
  "detections": {
    "foods": [
      {
        "label": "banana",
        "confidence": 0.94,
        "bounding_box": {
          "x1": 120,
          "y1": 220,
          "x2": 420,
          "y2": 540
        },
        "geometry": {
          "mask_area": 51230,
          "relative_size": 0.13
        }
      }
    ],
    "counts": {
      "banana": 1
    }
  },
  "nutrition": {
    "foods": [
      {
        "label": "banana",
        "confidence": 0.94,
        "nutrition": {
          "estimated_weight_g": 117,
          "calories": 104.13,
          "protein_g": 1.29,
          "fat_g": 0.35,
          "carbs_g": 26.67,
          "fiber_g": 3.04,
          "sugar_g": 14.27,
          "sodium_mg": 1.17
        }
      }
    ],
    "totals": {
      "calories": 104.13,
      "protein_g": 1.29,
      "fat_g": 0.35,
      "carbs_g": 26.67,
      "fiber_g": 3.04,
      "sugar_g": 14.27,
      "sodium_mg": 1.17
    }
  }
}
```

---

# How to Run

## 1. Clone Repository

```bash
git clone <repository-url>
cd food-plate-nutrition-calculator
```

---

## 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

### macOS/Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Build FAISS Vector Database

```bash
python -m database.build_vector_db
```

---

## 5. Run the Application

```bash
python -m uvicorn app:app --reload
```

---

## 6. Open Swagger UI

```
http://127.0.0.1:8000/docs
```

Upload an image and execute the `/detect` endpoint.

---

# Future Enhancements

* Fine-tune YOLO on Indian food datasets.
* Improve weight estimation using Depth Anything V2.
* Estimate food volume from segmentation masks.
* Generate meal summaries using an LLM.
* Recommend healthier food alternatives.
* Meal history and calorie tracking.
* Mobile application using React Native.
* Deploy using Docker and cloud platforms.

---

![alt text](<Screenshot 2026-07-01 at 5.19.34 PM.png>) 
![alt text](<Screenshot 2026-07-01 at 5.19.44 PM.png>)
