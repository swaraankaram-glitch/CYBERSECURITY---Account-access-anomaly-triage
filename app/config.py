"""
Application Configuration
"""

from pathlib import Path

# ----------------------------------------------------
# Project Paths
# ----------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

MODEL_DIR = PROJECT_ROOT / "models"

REPORT_DIR = PROJECT_ROOT / "reports"

# ----------------------------------------------------
# Files
# ----------------------------------------------------

MODEL_PATH = MODEL_DIR / "anomaly_model.pkl"

DEMO_DATASET = RAW_DATA_DIR / "auth_authz_failures_dataset.csv"

# ----------------------------------------------------
# Dashboard Settings
# ----------------------------------------------------

APP_TITLE = "🔐 Cybersecurity SOC Dashboard"

APP_SUBTITLE = (
    "Machine Learning Based Account Access Anomaly Detection"
)

REFRESH_INTERVAL = 1000          # milliseconds

STREAM_BATCH_SIZE = 5            # events/sec

MAX_ALERTS = 20

TOP_USERS = 10

TOP_LOCATIONS = 10

# ----------------------------------------------------
# Theme
# ----------------------------------------------------

PRIMARY_COLOR = "#00C853"

WARNING_COLOR = "#FFC107"

DANGER_COLOR = "#F44336"

BACKGROUND_COLOR = "#0E1117"