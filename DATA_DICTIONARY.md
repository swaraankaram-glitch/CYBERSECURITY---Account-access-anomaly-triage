# Data Dictionary

## Project

**CYBERSECURITY - Account Access Anomaly Triage**

---

## Dataset

Authentication and Authorization Failures Dataset

---

## Target Variable

| Column | Description | Data Type |
|---------|-------------|----------|
| suspicious_activity | Indicates whether the login event is suspicious | Boolean |

---

## Feature Dictionary

| Feature | Description | Data Type |
|---------|-------------|----------|
| timestamp | Date and time of the authentication event | Datetime |
| user_id | Unique identifier assigned to a user | String |
| username | Username used during authentication | String |
| ip_address | IP address from which the login originated | String |
| device_type | Type of device used for login (Desktop, Mobile, Tablet) | String |
| os_type | Operating system of the device | String |
| browser | Browser used during login | String |
| location | Geographic login location | String |
| login_method | Method used for authentication | String |
| success | Whether the login attempt was successful | Boolean |
| failure_reason | Reason for authentication failure (if any) | String |
| auth_type | Authentication mechanism used | String |
| account_status | Current status of the account | String |
| failed_attempts | Number of failed login attempts | Integer |
| mfa_enabled | Indicates whether Multi-Factor Authentication is enabled | Boolean |
| token_expired | Indicates whether the authentication token had expired | Boolean |
| session_duration | Duration of the login session (seconds) | Integer |
| password_age_days | Age of the user's password in days | Integer |
| role | User role within the system | String |
| privilege_level | Access privilege level assigned to the user | Integer |
| threat_level | Threat score associated with the authentication event | Integer |
| blocked | Indicates whether the login attempt was blocked | Boolean |
| error_code | Authentication error code (if applicable) | String |
| system_component | System component that generated the authentication event | String |

---

## Engineered Features

During preprocessing, the following features were derived from the `timestamp` column:

| Feature | Description |
|---------|-------------|
| hour | Hour of login (0–23) |
| day | Day of the month |
| month | Month of the year |
| weekday | Day of the week (0 = Monday, 6 = Sunday) |

---

## Removed Features

The following fields were excluded from model training to reduce dependence on direct personal identifiers:

| Feature | Reason |
|---------|--------|
| user_id | Unique identifier; not useful for generalization |
| username | Personally identifiable information (PII) |
| ip_address | Environment-specific identifier that may reduce model generalization |

---

## Missing Values

| Feature | Missing Values |
|---------|---------------:|
| failure_reason | 31,364 |
| error_code | 30,140 |

These missing values were expected because they are primarily populated for unsuccessful authentication attempts.

---

## Notes

- Dataset Size: **50,000 records**
- Total Features: **25**
- Target Variable: **suspicious_activity**
- Dataset Type: **Synthetic cybersecurity authentication logs**