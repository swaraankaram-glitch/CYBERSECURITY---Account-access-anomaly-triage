# 🔐 CYBERSECURITY - Account Access Anomaly Triage

## 📌 Project Overview

This project was developed as part of the **MindForgeAI Internship 2026 – Week 7 (Cybersecurity)**.

The objective is to build a Machine Learning system that identifies authentication and authorization events requiring further security investigation while minimizing unnecessary profiling of individual users.

The project follows the complete Machine Learning lifecycle, including:

- Problem framing
- Data governance
- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature engineering
- Model training
- Hyperparameter tuning
- Model evaluation
- Deployment using Streamlit
- Documentation and responsible AI considerations

---

# 🎯 Problem Statement

Modern organizations generate thousands of authentication events every day. Security teams cannot manually investigate every login attempt.

This project predicts whether a login event should be flagged for investigation based on authentication telemetry while avoiding the use of direct personal identifiers for decision-making.

---

# 👤 Stakeholder

- Security Operations Center (SOC) Analysts
- Cybersecurity Incident Response Teams
- Enterprise Security Administrators

---

# 🎯 Machine Learning Task

**Task Type:** Binary Classification

Target Variable:

```text
suspicious_activity
```

Classes:

- True → Suspicious Login
- False → Normal Login

---

# 📂 Dataset Information

**Dataset Name**

Authentication and Authorization Failures Dataset

**Source**

Kaggle

**Dataset Link**

https://www.kaggle.com/datasets/mirzayasirabdullah07/authentication-and-authorization-failures-dataset

**Owner**

Mirza Yasir Abdullah

**License**

Open dataset available on Kaggle for educational use.

---

# 📊 Dataset Summary

- Total Records: 50,000
- Features: 25
- Target Variable:
  - suspicious_activity
- Dataset Type:
  - Synthetic Cybersecurity Authentication Logs

Example attributes include:

- Timestamp
- Device Type
- Browser
- Login Method
- Authentication Type
- MFA Status
- Session Duration
- Threat Level
- Failed Attempts
- Account Status

---

# 🧹 Data Preprocessing

The following preprocessing steps were performed:

- Missing value analysis
- Duplicate detection
- Identifier removal
- Datetime feature extraction
- Feature engineering
- Train/Test split
- Pipeline-based preprocessing
- One-Hot Encoding
- Leakage prevention

---

# 📈 Exploratory Data Analysis

EDA included:

- Dataset overview
- Missing value analysis
- Duplicate analysis
- Target distribution
- Numerical feature distributions
- Correlation heatmap
- Categorical feature analysis
- Threat level distribution
- Authentication success analysis

---

# 🤖 Machine Learning Models

The following models were evaluated:

- Dummy Classifier (Baseline)
- Logistic Regression
- Decision Tree
- Random Forest

Hyperparameter tuning was performed using GridSearchCV.

---

# 📊 Final Results

| Model | Accuracy |
|--------|----------|
| Dummy Classifier | 50.34% |
| Logistic Regression | 50.68% |
| Decision Tree | 50.26% |
| Random Forest | 50.32% |

The Logistic Regression model produced the best overall balance of precision, recall and F1 score and was selected as the final model.

---

# 🚀 Deployment

The trained model is deployed using **Streamlit**.

Features include:

- Upload authentication log CSV
- Automated prediction
- Suspicious probability score
- Prediction summary
- Interactive charts
- Download predictions
- Limitation notice

Run locally:

```bash
streamlit run app/app.py
```

---

# 📁 Project Structure

```text
CYBERSECURITY---Account-access-anomaly-triage/
│
├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── models/
│   └── anomaly_model.pkl
│
├── notebooks/
│   ├── 01_EDA.ipynb
│   └── 02_Modeling.ipynb
│
├── reports/
│   └── figures/
│
├── src/
│   ├── data/
│   ├── features/
│   ├── train.py
│   ├── evaluate.py
│   └── predict.py
│
├── tests/
│   └── test_app.py
│
├── README.md
├── requirements.txt
├── DATA_CARD.md
├── DATA_DICTIONARY.md
├── MODEL_CARD.md
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project directory:

```bash
cd CYBERSECURITY---Account-access-anomaly-triage
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app/app.py
```

---

# ⚠️ Limitations

- Dataset is synthetic and may not reflect real-world authentication behavior.
- Model performance is only slightly above the baseline.
- Predictions are intended to support—not replace—human analysts.
- The system should not be used as the sole basis for security decisions.

---

# 🔮 Future Improvements

- Collect real enterprise authentication logs.
- Evaluate Gradient Boosting models.
- Explore anomaly detection algorithms such as Isolation Forest.
- Add explainable AI (SHAP/LIME).
- Integrate live SIEM log ingestion.
- Improve dashboard visualizations.

---

# 👩‍💻 Developer

**Swara Ankaram**

MindForgeAI Internship 2026

---

# 📜 License

This project is intended for educational and academic purposes as part of the MindForgeAI Internship Program.