# Data Card

## Project

**CYBERSECURITY – Account Access Anomaly Triage**

**MindForgeAI Internship 2026 – Week 7**

---

# 1. Dataset Overview

| Attribute       | Value                                                                                                  |
| --------------- | ------------------------------------------------------------------------------------------------------ |
| Dataset Name    | Authentication & Authorization Failures Dataset                                                        |
| Domain          | Cybersecurity                                                                                          |
| Source Platform | Kaggle                                                                                                 |
| Dataset Owner   | Mirza Yasir Abdullah Baig                                                                              |
| License         | Apache License 2.0                                                                                     |
| Dataset URL     | https://www.kaggle.com/datasets/mirzayasirabdullah07/authentication-and-authorization-failures-dataset |
| Total Records   | 50,000                                                                                                 |
| Total Features  | 25                                                                                                     |
| Data Type       | Tabular                                                                                                |
| File Format     | CSV                                                                                                    |

---

# 2. Dataset Description

The **Authentication & Authorization Failures Dataset** contains simulated authentication and authorization events that represent login attempts within an enterprise environment.

Each record corresponds to a single authentication event and contains information about the user, device, browser, operating system, authentication method, account status, session details, and security indicators.

The dataset is intended for cybersecurity research, anomaly detection, authentication analytics, risk scoring, visualization, and machine learning model development.

---

# 3. Intended Use

This dataset is intended for:

* Authentication anomaly detection
* Cybersecurity machine learning research
* Binary classification
* Exploratory Data Analysis (EDA)
* Feature engineering
* Educational purposes
* Security analytics
* Model evaluation and comparison

---

# 4. Out-of-Scope Use

This dataset must **not** be used for:

* Employee surveillance
* Automated account suspension
* Identity verification
* User profiling
* Disciplinary decisions
* Any automated decision affecting individual users without human review

---

# 5. Unit of Analysis

Each row represents **one authentication or authorization event** generated during an account access attempt.

---

# 6. Dataset Features

The dataset contains the following attributes:

| Column Name         | Description                                |
| ------------------- | ------------------------------------------ |
| timestamp           | Date and time of the authentication event  |
| user_id             | Unique user identifier                     |
| username            | Username associated with the account       |
| ip_address          | IP address used during authentication      |
| device_type         | Device used for login                      |
| os_type             | Operating system                           |
| browser             | Web browser used                           |
| location            | Login location                             |
| login_method        | Authentication method                      |
| success             | Authentication success status              |
| failure_reason      | Reason for authentication failure          |
| auth_type           | Authentication mechanism                   |
| account_status      | Current account status                     |
| failed_attempts     | Number of failed login attempts            |
| mfa_enabled         | Multi-Factor Authentication status         |
| token_expired       | Authentication token status                |
| session_duration    | User session duration                      |
| password_age_days   | Password age in days                       |
| role                | User role                                  |
| privilege_level     | User privilege level                       |
| suspicious_activity | Security indicator for suspicious activity |
| threat_level        | Assigned threat severity                   |
| blocked             | Whether access was blocked                 |
| error_code          | Authentication error code                  |
| system_component    | Component generating the event             |

A detailed description of each feature is provided in **`data_dictionary.csv`**.

---

# 7. Target Variable

For this project, the primary target variable is:

**`suspicious_activity`**

Target Classes:

* **0 — Normal Authentication Event**
* **1 — Suspicious Authentication Event**

This target aligns with the project objective of identifying authentication events that require investigation.

---

# 8. Data Collection

The dataset was obtained from the public Kaggle repository and consists of simulated enterprise authentication events designed for cybersecurity analysis and machine learning experimentation.

No additional external datasets are merged into this project.

---

# 9. Data Quality Assessment

The dataset will be evaluated for:

* Missing values
* Duplicate records
* Invalid values
* Data type consistency
* Outliers
* Class imbalance
* Timestamp consistency
* Feature distributions

Any preprocessing performed will be fully documented in the modeling notebook.

---

# 10. Sensitive Attributes

The following columns contain personally identifiable or security-sensitive information:

* user_id
* username
* ip_address

These attributes will **not** be used directly for model training.

They will either be:

* removed,
* anonymized,
* or excluded from feature engineering.

---

# 11. Privacy Considerations

This project follows privacy-by-design principles.

To reduce privacy risks:

* Remove direct identifiers before training.
* Avoid learning user identities.
* Base predictions on authentication behavior rather than personal information.
* Store the original dataset separately from processed datasets.
* Restrict access to raw data.

---

# 12. Ethical Considerations

The proposed machine learning model is intended only as a decision-support system.

It should:

* assist Security Operations Center analysts,
* reduce manual investigation effort,
* improve response time,
* preserve user privacy,
* and never replace human judgement.

Predictions should always be reviewed by qualified cybersecurity professionals.

---

# 13. Dataset Limitations

Potential limitations include:

* Simulated authentication events may not perfectly represent real enterprise environments.
* Attack patterns may not cover every modern authentication threat.
* The dataset may exhibit class imbalance.
* Security behavior evolves over time, introducing concept drift.
* Performance on public datasets may differ from production environments.

---

# 14. Data Governance

The project follows the MindForgeAI Week 7 data governance requirements.

The original dataset remains immutable.

Project structure:

```text
data/
├── raw/
├── interim/
├── processed/
├── data_dictionary.csv
└── source_record.md
```

The preprocessing pipeline is fully reproducible and all transformations are documented.

---

# 15. Storage Policy

The dataset is stored as follows:

* **Raw Dataset:** `data/raw/`
* **Intermediate Files:** `data/interim/`
* **Processed Dataset:** `data/processed/`

The raw dataset is never modified directly.

---

# 16. Version Information

| Attribute         | Value                                |
| ----------------- | ------------------------------------ |
| Data Card Version | 1.0                                  |
| Last Updated      | 21 July 2026                         |
| Prepared For      | MindForgeAI Internship 2026 – Week 7 |

---

# 17. Conclusion

This Data Card documents the characteristics, intended use, governance, privacy considerations, and limitations of the **Authentication & Authorization Failures Dataset** used in the **CYBERSECURITY – Account Access Anomaly Triage** project. It supports transparency, reproducibility, and responsible machine learning practices throughout the project lifecycle.