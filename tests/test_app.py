from pathlib import Path
import joblib
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

MODEL_PATH = PROJECT_ROOT / "models" / "anomaly_model.pkl"

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "auth_authz_failures_dataset.csv"


def prepare_data(df):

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

    return df


def test_model_exists():
    assert MODEL_PATH.exists(), "Model file not found."


def test_dataset_exists():
    assert DATA_PATH.exists(), "Dataset file not found."


def test_required_columns():

    df = pd.read_csv(DATA_PATH)

    required_columns = [

        "timestamp",
        "user_id",
        "username",
        "ip_address",
        "device_type",
        "os_type",
        "browser",
        "location",
        "login_method",
        "success",
        "failure_reason",
        "auth_type",
        "account_status",
        "failed_attempts",
        "mfa_enabled",
        "token_expired",
        "session_duration",
        "password_age_days",
        "role",
        "privilege_level",
        "blocked",
        "error_code",
        "system_component",
        "suspicious_activity"

    ]

    for col in required_columns:
        assert col in df.columns


def test_model_prediction():

    model = joblib.load(MODEL_PATH)

    df = pd.read_csv(DATA_PATH)

    df = prepare_data(df)

    predictions = model.predict(df)

    assert len(predictions) == len(df)


def test_prediction_values():

    model = joblib.load(MODEL_PATH)

    df = pd.read_csv(DATA_PATH)

    df = prepare_data(df)

    predictions = model.predict(df)

    unique_values = set(predictions)

    assert unique_values.issubset({0, 1, False, True})