import joblib
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "auth_authz_failures_dataset.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "anomaly_model.pkl"


def main():

    df = pd.read_csv(DATA_PATH)

    # Remove identifier columns
    df = df.drop(
        columns=["user_id", "username", "ip_address"],
        errors="ignore"
    )

    # Timestamp features
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    df["hour"] = df["timestamp"].dt.hour
    df["day"] = df["timestamp"].dt.day
    df["month"] = df["timestamp"].dt.month
    df["weekday"] = df["timestamp"].dt.weekday

    df = df.drop(columns=["timestamp"])

    X = df.drop(columns=["suspicious_activity"])
    y = df["suspicious_activity"]

    categorical = X.select_dtypes(include="object").columns.tolist()

    numerical = X.select_dtypes(exclude="object").columns.tolist()

    preprocessor = ColumnTransformer(

        transformers=[

            (
                "cat",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="most_frequent")),
                    ("encoder", OneHotEncoder(handle_unknown="ignore"))
                ]),
                categorical
            ),

            (
                "num",
                Pipeline([
                    ("imputer", SimpleImputer(strategy="median"))
                ]),
                numerical
            )
        ]
    )

    pipeline = Pipeline([

        ("preprocessor", preprocessor),

        ("classifier", LogisticRegression(max_iter=1000))
    ])

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.2,

        random_state=42
    )

    pipeline.fit(X_train, y_train)

    MODEL_PATH.parent.mkdir(exist_ok=True)

    joblib.dump(pipeline, MODEL_PATH)

    print("Model trained successfully!")

    print("Saved to:", MODEL_PATH)


if __name__ == "__main__":
    main()