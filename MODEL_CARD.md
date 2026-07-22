# Model Card

## Model Name

Account Access Anomaly Detection Model

---

## Version

1.0

---

## Project

CYBERSECURITY - Account Access Anomaly Triage

---

## Developer

Swara Ankaram

MindForgeAI Internship 2026

---

# Model Overview

This model predicts whether an authentication event should be flagged as suspicious for further investigation. It is intended to assist cybersecurity analysts by prioritizing login events that may require manual review.

The model is designed as a decision-support tool and should not be used as the sole basis for automated security actions.

---

# Model Type

- Supervised Machine Learning
- Binary Classification
- Logistic Regression (Selected Final Model)
- Scikit-learn Pipeline

---

# Target Variable

```text
suspicious_activity
```

Classes:

- False → Normal Login Event
- True → Suspicious Login Event

---

# Training Dataset

Dataset Name:

Authentication and Authorization Failures Dataset

Source:

Kaggle

Dataset Link:

https://www.kaggle.com/datasets/mirzayasirabdullah07/authentication-and-authorization-failures-dataset

Dataset Size:

- Records: 50,000
- Features: 25

---

# Input Features

The model uses authentication-related features, including:

- Device Type
- Operating System
- Browser
- Location
- Login Method
- Authentication Type
- Account Status
- Failed Attempts
- MFA Enabled
- Token Expired
- Session Duration
- Password Age
- Role
- Privilege Level
- Threat Level
- Blocked Status
- Error Code
- System Component
- Timestamp-derived Features
  - Hour
  - Day
  - Month
  - Weekday

Direct identifiers such as User ID, Username and IP Address are removed before prediction.

---

# Preprocessing

The following preprocessing steps were applied:

- Missing value handling
- Removal of duplicate records
- Removal of identifier columns
- Datetime feature extraction
- One-Hot Encoding of categorical variables
- Pipeline-based preprocessing
- Train-Test split

---

# Performance

| Metric | Value |
|---------|-------|
| Accuracy | 50.68% |
| Precision | 50.40% |
| Recall | 43.13% |
| F1 Score | 46.48% |
| ROC-AUC | 50.84% |

---

# Intended Use

This model is intended to:

- Assist Security Operations Center (SOC) analysts.
- Prioritize authentication events for manual review.
- Demonstrate an end-to-end machine learning workflow for educational purposes.

---

# Out-of-Scope Uses

This model should **not** be used to:

- Automatically suspend or block user accounts.
- Make high-impact security decisions without human oversight.
- Assess employee trustworthiness or behavior.
- Operate in production environments without additional validation.

---

# Ethical Considerations

This project incorporates several responsible AI practices:

- Personal identifiers are removed before model prediction.
- The model is designed to support—not replace—human analysts.
- Predictions should always be reviewed before action is taken.
- The synthetic dataset may not represent all real-world authentication patterns.

---

# Limitations

- The dataset is synthetic.
- Model performance is only slightly above the baseline.
- Limited feature diversity compared to enterprise authentication systems.
- Performance may degrade when applied to real-world environments.

---

# Future Improvements

Potential improvements include:

- Collecting real enterprise authentication logs.
- Evaluating Gradient Boosting and XGBoost models.
- Exploring anomaly detection methods such as Isolation Forest.
- Adding Explainable AI techniques (SHAP/LIME).
- Supporting real-time log ingestion from SIEM platforms.
- Continuous model monitoring and retraining.

---

# Dependencies

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

---

# License

This model was developed for educational purposes as part of the MindForgeAI Internship 2026.next