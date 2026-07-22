# Problem Framing

## Project Title

**CYBERSECURITY – Account Access Anomaly Triage**

**MindForgeAI Internship 2026 – Week 7**

---

# 1. Background

Organizations generate thousands of authentication and authorization events every day across enterprise systems, cloud platforms, and business applications. While the majority of these login attempts are legitimate, some may indicate malicious activities such as credential theft, brute-force attacks, unauthorized access, account compromise, or suspicious authentication behavior.

Security Operations Center (SOC) analysts are responsible for reviewing authentication events and investigating suspicious activities. However, manually examining every login event is time-consuming, expensive, and often impractical due to the large volume of daily authentication logs.

This project develops a machine learning-based decision support system that prioritizes authentication events requiring investigation while maintaining user privacy and ensuring that final security decisions remain under human oversight.

---

# 2. Stakeholders

## Primary Stakeholder

**Security Operations Center (SOC) Analysts**

SOC analysts monitor authentication logs, investigate suspicious login attempts, and respond to potential cybersecurity incidents.

## Secondary Stakeholders

* Cybersecurity Engineers
* IT Security Administrators
* Risk Management Teams
* Organization Management
* Legitimate System Users

---

# 3. Business Problem

Large organizations generate continuous authentication logs from users accessing enterprise systems. These logs contain valuable security information but are too numerous for manual analysis.

The challenge is to identify login events that are most likely to represent suspicious or unauthorized behavior so that analysts can prioritize investigations efficiently.

---

# 4. Operational Decision

For every authentication event, determine whether the event should be **flagged for manual investigation**.

Possible outcomes:

* **Normal Authentication Event**
* **Requires Investigation**

The model provides recommendations only. The final investigation decision is always made by a human analyst.

---

# 5. Unit of Analysis

Each row in the dataset represents **one authentication or authorization event** generated during an account access attempt.

Each record contains contextual information available at the time of login, including:

* Authentication timestamp
* Device information
* Operating system
* Browser
* Geographic location
* Login method
* Authentication type
* Account status
* Failed login attempts
* Multi-factor authentication (MFA) status
* Password age
* Privilege level
* Session duration
* Security-related indicators

---

# 6. Machine Learning Task

The primary machine learning task is **Binary Classification**.

The objective is to classify each authentication event as either:

* **Normal**
* **Requires Investigation**

The project may additionally compare an **Isolation Forest** model as an anomaly detection baseline.

---

# 7. Target Variable

Based on the dataset, candidate security-related target columns include:

* `suspicious_activity`
* `blocked`
* `threat_level`

For this project, **`suspicious_activity`** will be used as the primary target variable because it directly indicates whether an authentication event exhibits suspicious behavior requiring analyst attention.

Target classes:

* **0 – Normal**
* **1 – Suspicious Activity**

---

# 8. Prediction Time Boundary

Predictions must be generated **immediately after an authentication event is recorded**.

Only information available at the time of login may be used.

The following information is **not permitted** during prediction:

* Future login events
* Future investigation results
* Future account status changes
* Information generated after the authentication event

This prevents data leakage and reflects real-world deployment conditions.

---

# 9. Available Features

Examples of features available during prediction include:

* Device Type
* Operating System
* Browser
* Location
* Login Method
* Authentication Type
* Failed Attempts
* MFA Enabled
* Password Age
* Session Duration
* Account Status
* Privilege Level
* Token Expiration Status
* Error Code
* System Component

Direct identifiers such as **`username`**, **`user_id`**, and **`ip_address`** will be removed or anonymized before model training to preserve privacy.

---

# 10. Constraints

The solution should satisfy the following operational requirements:

* Support near real-time inference.
* Handle large volumes of authentication events.
* Preserve user privacy.
* Prevent data leakage.
* Handle class imbalance effectively.
* Integrate easily with existing SOC workflows.
* Produce interpretable predictions.

---

# 11. Harm Analysis

## False Positive

A legitimate login event is incorrectly flagged.

Possible consequences:

* Increased analyst workload.
* Alert fatigue.
* Delayed investigation of genuine threats.
* Reduced trust in the system.

---

## False Negative

A suspicious login event is incorrectly classified as normal.

Possible consequences:

* Unauthorized system access.
* Data breaches.
* Financial losses.
* Regulatory non-compliance.
* Reputational damage.

Because cybersecurity prioritizes attack detection, **False Negatives are considered significantly more costly than False Positives.**

---

## Cost of Not Using Machine Learning

Without an intelligent prioritization system:

* Every login event requires manual review.
* Analysts spend excessive time on legitimate events.
* Detection of real attacks becomes slower.
* Operational costs increase.
* Critical threats may be overlooked.

---

# 12. Success Criteria

The proposed solution will be considered successful if it:

* Outperforms the baseline model.
* Achieves high Recall while maintaining acceptable Precision.
* Demonstrates stable cross-validation performance.
* Generalizes well to unseen authentication events.
* Produces interpretable predictions suitable for SOC analysts.

---

# 13. Evaluation Metrics

Primary evaluation metrics:

* Precision
* Recall
* F1-Score
* ROC-AUC

Supporting evaluation:

* Confusion Matrix
* Cross-validation Mean
* Cross-validation Standard Deviation
* Feature Importance
* Error Analysis

Given the higher cost of missed attacks, **Recall** will be treated as the most important evaluation metric.

---

# 14. Baseline

A **Dummy Classifier** predicting the majority class will serve as the baseline.

All candidate machine learning models must demonstrate improved performance over this baseline.

---

# 15. Assumptions

* Authentication logs accurately represent login events.
* The dataset is representative of typical enterprise authentication behavior.
* Suspicious activity labels are sufficiently reliable for supervised learning.
* Future login information is unavailable at prediction time.

---

# 16. Ethical and Privacy Considerations

This project follows responsible AI principles by:

* Removing or anonymizing personally identifiable information (PII).
* Avoiding user profiling.
* Using behavioral event characteristics rather than personal identity.
* Supporting human analysts rather than replacing them.
* Ensuring predictions are used only for investigation prioritization.

---

# 17. Scope

## Included

* Authentication event analysis
* Suspicious login detection
* Binary classification
* Exploratory Data Analysis (EDA)
* Feature engineering
* Model comparison
* Hyperparameter tuning
* Streamlit deployment

## Excluded

* Automated account suspension
* Identity verification
* Malware detection
* Network intrusion detection
* Incident response automation
* User behavior profiling

---

# 18. Conclusion

This project aims to develop a reliable, privacy-aware machine learning system that assists Security Operations Center analysts in identifying authentication events that warrant further investigation. By prioritizing suspicious login activity, the proposed solution helps improve incident response efficiency while maintaining responsible AI practices, protecting user privacy, and ensuring that final security decisions remain under human oversight.