import joblib
import pandas as pd

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

MODEL_PATH = PROJECT_ROOT / "models" / "anomaly_model.pkl"

model = joblib.load(MODEL_PATH)


def predict(csv_path):

    df = pd.read_csv(csv_path)

    if "suspicious_activity" in df.columns:
        df = df.drop(columns=["suspicious_activity"])

    df = df.drop(
        columns=["user_id", "username", "ip_address"],
        errors="ignore"
    )

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    df["hour"] = df["timestamp"].dt.hour
    df["day"] = df["timestamp"].dt.day
    df["month"] = df["timestamp"].dt.month
    df["weekday"] = df["timestamp"].dt.weekday

    df = df.drop(columns=["timestamp"])

    predictions = model.predict(df)

    probabilities = model.predict_proba(df)[:, 1]

    results = df.copy()

    results["Prediction"] = predictions

    results["Probability"] = probabilities

    return results


if __name__ == "__main__":

    output = predict(
        PROJECT_ROOT / "data" / "raw" / "auth_authz_failures_dataset.csv"
    )

    print(output.head())