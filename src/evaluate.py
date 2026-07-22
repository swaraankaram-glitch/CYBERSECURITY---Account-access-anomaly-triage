import joblib
import pandas as pd

from pathlib import Path

from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "auth_authz_failures_dataset.csv"

MODEL_PATH = PROJECT_ROOT / "models" / "anomaly_model.pkl"


df = pd.read_csv(DATA_PATH)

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

X = df.drop(columns=["suspicious_activity"])
y = df["suspicious_activity"]

model = joblib.load(MODEL_PATH)

predictions = model.predict(X)

print("Accuracy:")

print(accuracy_score(y, predictions))

print()

print(classification_report(y, predictions))