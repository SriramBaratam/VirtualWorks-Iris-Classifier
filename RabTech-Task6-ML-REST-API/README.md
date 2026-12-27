# Task 6 — Real-Time ML Inference REST API & Capstone

**Author:** Sriram Baratam  
**Stack:** Python, scikit-learn, FastAPI, Pydantic, Docker, pytest

## Project overview

This repository packages a scikit-learn classification pipeline behind a JSON REST API. It includes a model-training script, schema validation, prediction probabilities, automated API tests, pinned Python dependencies and a Dockerfile.

The example uses the Wisconsin Diagnostic Breast Cancer dataset included in scikit-learn. The label convention is **0 = benign, 1 = malignant**.

> **Important:** This is an educational software demonstration only. It is not a medical device and must never be used for diagnosis, treatment or other clinical decisions.

## Repository structure

```text
RabTech-Task6-ML-REST-API/
├── app/
│   ├── main.py
│   └── train_model.py
├── tests/
│   └── test_api.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## Run locally

Python 3.11 is recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app/train_model.py
uvicorn app.main:app --reload
```

Open the interactive API documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

The service also creates the model artifact automatically at startup if it is missing.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Service information |
| GET | `/health` | Health and model-loaded status |
| GET | `/features` | Required input feature names |
| POST | `/predict` | Return class and probabilities |

### Prediction request

The request body must contain a `features` object with every feature name returned by `GET /features`. Values must be numeric. Unknown or missing feature names receive HTTP 422.

Example request structure:

```json
{
  "features": {
    "radius_mean": 14.0
  }
}
```

The example above is intentionally incomplete and will return HTTP 422. To obtain a complete valid payload, call `GET /features` and supply all returned feature names.

### Prediction response

```json
{
  "prediction": 0,
  "predicted_class": "benign",
  "probabilities": {
    "benign": 0.91,
    "malignant": 0.09
  },
  "model_version": "1.0.0",
  "disclaimer": "Educational demo only; not for medical diagnosis or treatment."
}
```

The values above illustrate the response shape only; actual predictions and probabilities depend on the input.

## Run tests

From the repository root:

```bash
pytest -q
```

Tests cover the root and health endpoints, feature schema, successful prediction response, probability format, and invalid feature names.

## Build and run with Docker

From the Task 6 directory:

```bash
docker build -t task6-ml-api .
docker run --rm -p 8000:8000 task6-ml-api
```

Then open [http://localhost:8000/docs](http://localhost:8000/docs).

## System architecture

1. A client sends a JSON request to `POST /predict`.
2. FastAPI and Pydantic validate the request structure.
3. The API checks that all expected feature names are present and no unexpected names were supplied.
4. The saved scikit-learn pipeline applies imputation, scaling and classification.
5. The API returns the predicted class and class probabilities as JSON.

## Model artifact

Run `python app/train_model.py` to generate `app/champion_model.joblib`. The model is generated from the scikit-learn bundled dataset so no external CSV download is needed. The API trains it on first startup if the artifact is absent.

## Limitations

- The model and data are intended only for demonstrating API packaging.
- No clinical validation, fairness audit, security review or production monitoring is provided.
- Do not expose this demo publicly or use its output to make healthcare decisions.
