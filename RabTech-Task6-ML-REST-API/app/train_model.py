"""Train and save the Task 6 scikit-learn champion pipeline.

Uses the same public Wisconsin Diagnostic Breast Cancer dataset as Task 4.
Labels are normalized to 0=benign and 1=malignant. This is an educational
demo only and must not be used for clinical decisions.
"""
from pathlib import Path
import joblib
from sklearn.datasets import load_breast_cancer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "champion_model.joblib"


def train_and_save():
    dataset = load_breast_cancer(as_frame=True)
    X = dataset.data
    # sklearn's original target: 0=malignant, 1=benign.
    # Convert to Task 4 convention: 0=benign, 1=malignant.
    y = (dataset.target == 0).astype(int)

    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(
            C=1.0, max_iter=3000, class_weight="balanced", random_state=42
        )),
    ])
    pipeline.fit(X, y)
    artifact = {
        "model": pipeline,
        "feature_names": list(X.columns),
        "classes": {0: "benign", 1: "malignant"},
        "target_note": "Educational demonstration only; not for medical use.",
    }
    joblib.dump(artifact, MODEL_PATH)
    print(f"Saved model artifact to {MODEL_PATH}")
    return artifact


if __name__ == "__main__":
    train_and_save()
