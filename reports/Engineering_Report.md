# Engineering Report

## Project Title

**CYBERSECURITY - Account Access Anomaly Triage**

---

# 1. Introduction

Modern organizations process thousands of authentication and authorization events every day. These events contain valuable information that helps security teams identify suspicious account access attempts, compromised credentials, brute-force attacks, and unauthorized login activities.

Manually reviewing every authentication event is both time-consuming and impractical. Machine Learning offers an efficient way to prioritize authentication events by identifying patterns associated with suspicious behavior.

This project develops a machine learning-based anomaly triage system capable of assisting cybersecurity analysts by automatically identifying login events that may require further investigation.

The project was completed as part of the **MindForgeAI Internship 2026** and follows the complete machine learning engineering workflow, including problem framing, exploratory data analysis, preprocessing, model development, evaluation, deployment, and documentation.

---

# 2. Problem Statement

Security Operations Centers (SOCs) receive a large volume of authentication logs every day. Analysts must identify which login attempts deserve immediate attention.

The objective of this project is to build a binary classification model that predicts whether an authentication event is suspicious based on login characteristics while minimizing reliance on personally identifiable information.

The system aims to:

- Reduce manual investigation effort.
- Prioritize suspicious login attempts.
- Demonstrate an end-to-end machine learning workflow.
- Promote responsible AI practices by removing direct identifiers.

---

# 3. Dataset Description

The project uses the **Authentication and Authorization Failures Dataset** published on Kaggle.

Dataset characteristics:

- Records: **50,000**
- Features: **25**
- Target Variable:
  - `suspicious_activity`

The dataset contains authentication telemetry including:

- Device information
- Browser
- Operating system
- Login method
- Session duration
- Failed login attempts
- Authentication type
- MFA status
- Threat level
- Account status
- System component

Direct identifiers such as User ID, Username, and IP Address were removed prior to model training to reduce dependency on personally identifiable information.

---

# 4. Exploratory Data Analysis

Exploratory Data Analysis (EDA) was conducted to better understand the structure and quality of the dataset.

The following analyses were performed:

- Dataset overview
- Data type inspection
- Missing value analysis
- Duplicate detection
- Unique value analysis
- Numerical feature distributions
- Categorical feature distributions
- Target class distribution
- Threat level analysis
- Correlation analysis

The dataset contained missing values primarily in the `failure_reason` and `error_code` columns. These missing values were expected because successful login attempts do not generate authentication failures.

No duplicate records were detected.

The target classes were nearly balanced, with approximately half the observations labeled as suspicious.

---

# 5. Data Preprocessing

Several preprocessing steps were applied before training.

These included:

- Removal of identifier columns
- Datetime conversion
- Timestamp feature extraction
- Missing value imputation
- One-Hot Encoding for categorical variables
- Train-Test split
- Pipeline-based preprocessing

Additional features extracted from the timestamp included:

- Hour
- Day
- Month
- Weekday

This improved the model's ability to capture temporal login patterns.

---

# 6. Model Development

Multiple machine learning algorithms were evaluated.

Models included:

- Dummy Classifier
- Logistic Regression
- Decision Tree
- Random Forest

A Dummy Classifier established the baseline performance.

Hyperparameter tuning was performed using GridSearchCV to identify the best-performing Logistic Regression configuration.

The complete preprocessing and modeling workflow was encapsulated inside a Scikit-learn Pipeline.

---

# 7. Model Evaluation

The following evaluation metrics were used:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

Final Logistic Regression Performance:

| Metric | Value |
|---------|-------|
| Accuracy | 50.68% |
| Precision | 50.40% |
| Recall | 43.13% |
| F1 Score | 46.48% |
| ROC-AUC | 50.84% |

Although the model performed only slightly better than the baseline, it successfully demonstrated the complete machine learning engineering workflow.

The relatively modest performance is expected because the dataset is synthetic and contains limited predictive relationships.

---

# 8. Deployment

The trained model was deployed using **Streamlit**.

The application allows users to:

- Upload authentication log CSV files.
- Automatically generate anomaly predictions.
- Display suspicious probability scores.
- Visualize prediction summaries.
- Download prediction results.

The deployment demonstrates how machine learning models can be integrated into an interactive application for analyst support.

---

# 9. Responsible AI Considerations

Several responsible AI principles were incorporated throughout the project.

### Privacy

Personally identifiable information (PII) such as usernames, user IDs, and IP addresses were excluded from model training.

### Human Oversight

The system is intended to assist analysts rather than replace human decision-making.

### Transparency

The application clearly communicates its limitations and provides prediction probabilities instead of making opaque decisions.

### Fairness

The project uses a synthetic dataset for educational purposes. Real-world deployment would require fairness assessments across different user populations and environments.

---

# 10. Limitations

This project has several limitations:

- Synthetic dataset
- Limited feature diversity
- Moderate predictive performance
- No real-time log ingestion
- No explainable AI implementation

Consequently, the system should not be deployed directly into production environments without additional validation and testing.

---

# 11. Future Improvements

Future enhancements may include:

- Real enterprise authentication logs
- Isolation Forest anomaly detection
- Gradient Boosting and XGBoost
- Explainable AI (SHAP/LIME)
- Continuous model retraining
- Integration with SIEM platforms
- Real-time authentication monitoring
- Automated alert generation

---

# 12. Conclusion

This project successfully demonstrates the complete lifecycle of a machine learning engineering project within a cybersecurity context.

Beginning with problem framing and data exploration, the project progressed through preprocessing, feature engineering, model development, evaluation, deployment, and comprehensive documentation.

Although the predictive performance remains modest due to the characteristics of the synthetic dataset, the project provides a strong foundation for understanding machine learning applications in cybersecurity and demonstrates best practices in responsible AI, reproducible workflows, and software engineering.

---

# References

1. Kaggle. Authentication and Authorization Failures Dataset.

2. Scikit-learn Documentation.

3. Streamlit Documentation.

4. Pandas Documentation.

5. NumPy Documentation.

6. MindForgeAI Internship 2026 Course Material.