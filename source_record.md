# Dataset Source Record

## Project

**CYBERSECURITY – Account Access Anomaly Triage**

**MindForgeAI Internship 2026 – Week 7**

---

# 1. Purpose

This document records the origin, acquisition, licensing, governance, and handling of the dataset used in this project. It supports transparency, reproducibility, and responsible machine learning practices by documenting how the dataset was obtained and managed throughout the project lifecycle.

---

# 2. Dataset Information

| Attribute                 | Value                                                                                                  |
| ------------------------- | ------------------------------------------------------------------------------------------------------ |
| Dataset Name              | Authentication & Authorization Failures Dataset                                                        |
| Source Platform           | Kaggle                                                                                                 |
| Dataset URL               | https://www.kaggle.com/datasets/mirzayasirabdullah07/authentication-and-authorization-failures-dataset |
| Dataset Owner / Publisher | Mirza Yasir Abdullah Baig                                                                              |
| License                   | Apache License 2.0                                                                                     |
| File Format               | CSV                                                                                                    |
| Total Records             | 50,000                                                                                                 |
| Total Columns             | 25                                                                                                     |
| Retrieval Date            | 21 July 2026                                                                                           |

---

# 3. Dataset Description

The dataset contains simulated authentication and authorization events generated within an enterprise environment. Each record represents a single login attempt or authentication event and includes contextual information such as device type, operating system, browser, authentication method, session characteristics, account status, failed login attempts, privilege level, and security indicators.

The dataset is intended for cybersecurity analytics, authentication anomaly detection, machine learning experimentation, and educational research.

---

# 4. Original Dataset Schema

| Attribute        | Value                            |
| ---------------- | -------------------------------- |
| Rows             | 50,000                           |
| Columns          | 25                               |
| Format           | CSV                              |
| Unit of Analysis | One authentication event per row |

### Original Columns

```text
timestamp
user_id
username
ip_address
device_type
os_type
browser
location
login_method
success
failure_reason
auth_type
account_status
failed_attempts
mfa_enabled
token_expired
session_duration
password_age_days
role
privilege_level
suspicious_activity
threat_level
blocked
error_code
system_component
```

---

# 5. Data Acquisition Method

The dataset was downloaded manually from the Kaggle dataset repository.

Acquisition process:

1. Access the official Kaggle dataset page.
2. Download the dataset archive.
3. Extract the CSV file.
4. Store the original dataset in the `data/raw/` directory without modification.

The original dataset remains unchanged throughout the project.

---

# 6. Raw Data Storage

The raw dataset is stored separately from processed data.

Project structure:

```text
data/
├── raw/
│   └── auth_authz_failures_dataset.csv
├── interim/
├── processed/
└── data_dictionary.csv
```

The raw dataset is treated as **immutable** and is never edited directly.

---

# 7. Data Preparation

All preprocessing operations are performed on copies of the raw dataset.

Typical preprocessing steps include:

* Removing duplicate records.
* Handling missing values.
* Correcting inconsistent data types.
* Encoding categorical variables.
* Scaling numerical features where required.
* Removing direct identifiers.
* Creating engineered features after data splitting.
* Building preprocessing pipelines for reproducibility.

No modifications are performed on the original dataset.

---

# 8. Privacy and Security

The dataset contains fields that may identify users or expose sensitive authentication information.

Sensitive attributes include:

* user_id
* username
* ip_address

To preserve privacy:

* Direct identifiers are removed before model training.
* Authentication behaviour rather than identity is used for prediction.
* The raw dataset is stored separately from processed datasets.
* Access to raw data is restricted.

---

# 9. Data Governance

This project follows the data governance principles outlined in the MindForgeAI Week 7 guide.

Key practices include:

* Maintaining an immutable copy of the raw dataset.
* Recording dataset provenance.
* Documenting preprocessing steps.
* Preventing data leakage.
* Respecting the dataset license.
* Preserving reproducibility.
* Separating raw, intermediate, and processed data.

---

# 10. Data Quality

The dataset will be assessed for:

* Missing values
* Duplicate records
* Invalid values
* Outliers
* Data consistency
* Class imbalance
* Timestamp validity
* Feature distributions

Findings from the data quality assessment will be documented in the Exploratory Data Analysis notebook.

---

# 11. Dataset Limitations

The following limitations should be considered:

* The dataset contains simulated authentication events rather than production enterprise logs.
* Modern attack techniques may not be fully represented.
* Authentication behaviour may evolve over time, resulting in concept drift.
* Public datasets may not fully reflect every real-world deployment environment.
* Some classes may be imbalanced, requiring appropriate evaluation metrics.

---

# 12. Derived Files

The following project artifacts are generated from the raw dataset:

```text
data/
├── raw/
│   └── auth_authz_failures_dataset.csv
├── interim/
├── processed/
├── data_dictionary.csv
└── source_record.md
```

---

# 13. Reproducibility

Any user should be able to reproduce the data preparation process by:

1. Downloading the dataset from the official Kaggle repository.
2. Placing the extracted CSV file in the `data/raw/` directory.
3. Running the preprocessing pipeline.
4. Generating the processed dataset used for model training.

All preprocessing scripts and notebooks are included in the project repository.

---

# 14. Version History

| Version | Date         | Description                            |
| ------- | ------------ | -------------------------------------- |
| 1.0     | 21 July 2026 | Initial dataset source record created. |

---

# 15. Approval

This Source Record documents the provenance, acquisition, governance, and handling of the **Authentication & Authorization Failures Dataset** used in the **CYBERSECURITY – Account Access Anomaly Triage** project. It supports transparency, reproducibility, and responsible machine learning practices in accordance with the MindForgeAI Week 7 Machine Learning Execution Guide.