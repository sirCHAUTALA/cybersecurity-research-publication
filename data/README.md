# Data Directory

This directory contains all survey data used in the research study "Cybersecurity Awareness Among Working Professionals in Tech and Non-Tech Fields."

## Directory Structure

- `raw/` - Original, unprocessed survey responses (anonymized)
- `processed/` - Cleaned and processed data ready for analysis

## Data Collection

- **Survey Period**: [Add dates]
- **Sample Size**: 2,000 professionals
- **Industries Covered**: IT, Finance, Healthcare, Education, Government, and others
- **Geographic Scope**: India (primarily Delhi NCR region)

## Privacy and Ethics

All data has been **anonymized** to protect participant privacy:
- No personally identifiable information (PII) is included
- IP addresses, email addresses, and names have been removed
- Demographic information is aggregated where necessary
- Data collection followed ethical research guidelines
- Participants provided informed consent

## Data Dictionary

### Demographics

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `respondent_id` | String | Unique anonymized identifier | R0001-R2000 |
| `age_group` | Categorical | Age range of respondent | 18-25, 26-35, 36-45, 46-55, 56+ |
| `gender` | Categorical | Gender identity | Male, Female, Non-binary, Prefer not to say |
| `education_level` | Categorical | Highest education completed | High School, Bachelor's, Master's, PhD, Other |
| `years_experience` | Integer | Years of professional experience | 0-40 |
| `industry_type` | Categorical | Primary industry classification | Tech, Non-Tech |
| `specific_industry` | Categorical | Detailed industry sector | IT, Finance, Healthcare, Education, Government, Other |
| `job_role` | Categorical | General job category | Technical, Management, Administrative, Other |
| `company_size` | Categorical | Number of employees | 1-50, 51-200, 201-1000, 1001+ |

### Cybersecurity Training

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `received_training` | Boolean | Ever received cybersecurity training | Yes, No |
| `training_frequency` | Categorical | How often training is provided | Never, Once, Annually, Semi-annually, Quarterly, Monthly |
| `training_type` | Categorical | Format of training received | None, Online, In-person, Both, Other |
| `training_duration` | Categorical | Typical training session length | None, <1hr, 1-2hrs, 3-4hrs, Full day, Multiple days |
| `last_training_date` | Categorical | When last training occurred | Never, >2 years, 1-2 years, 6-12 months, <6 months |

### Password Management

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `password_update_frequency` | Categorical | How often passwords are changed | Never, >1 year, 6-12 months, 4-6 months, 1-3 months, Monthly |
| `password_complexity` | Categorical | Typical password characteristics | Simple, Moderate, Complex |
| `password_reuse` | Categorical | Uses same password for multiple accounts | Always, Often, Sometimes, Rarely, Never |
| `password_manager_use` | Boolean | Uses password management tool | Yes, No |
| `password_length` | Categorical | Typical password length | <8, 8-10, 11-15, 16+ characters |

### Multi-Factor Authentication (MFA)

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `mfa_awareness` | Boolean | Knows what MFA is | Yes, No |
| `mfa_usage_frequency` | Categorical | How often MFA is used | Never, Rarely, Sometimes, Often, Always |
| `mfa_work_accounts` | Boolean | Uses MFA for work accounts | Yes, No, Not Applicable |
| `mfa_personal_accounts` | Boolean | Uses MFA for personal accounts | Yes, No |
| `mfa_type` | Categorical | Type of MFA used | None, SMS, Email, Authenticator App, Biometric, Hardware Key, Multiple |

### Email Security and Phishing

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `email_verification` | Categorical | Verifies sender before clicking links | Never, Rarely, Sometimes, Often, Always |
| `phishing_awareness` | Categorical | Confidence in identifying phishing | Very Low, Low, Moderate, High, Very High |
| `phishing_victim` | Boolean | Ever fallen victim to phishing | Yes, No, Unsure |
| `phishing_reporting` | Boolean | Reports suspicious emails | Yes, No, Sometimes |
| `attachment_caution` | Categorical | Caution with email attachments | Never careful, Rarely, Sometimes, Often, Always careful |

### VPN and Network Security

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `vpn_usage` | Categorical | Uses VPN for remote work | Never, Rarely, Sometimes, Often, Always |
| `vpn_awareness` | Boolean | Knows what VPN is | Yes, No |
| `public_wifi_usage` | Categorical | Uses public WiFi for work | Never, Rarely, Sometimes, Often, Always |
| `home_network_security` | Categorical | Home network security level | Unsecured, Basic, Moderate, Strong |
| `remote_work_frequency` | Categorical | How often works remotely | Never, Rarely, Sometimes, Often, Always |

### Organizational Policies

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `company_has_policy` | Boolean | Company has cybersecurity policy | Yes, No, Unsure |
| `policy_awareness` | Categorical | Familiarity with company policy | Not aware, Slightly aware, Moderately aware, Very aware |
| `policy_enforcement` | Categorical | How strictly policy is enforced | Not enforced, Rarely, Sometimes, Often, Strictly |
| `policy_updates` | Categorical | Frequency of policy updates | Never, Rarely, Annually, Semi-annually, Quarterly |
| `incident_reporting_process` | Boolean | Knows how to report security incidents | Yes, No |

### Security Confidence and Concerns

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `threat_identification_confidence` | Categorical | Confidence identifying threats | Very Low, Low, Moderate, High, Very High |
| `top_security_concern` | Categorical | Primary cybersecurity worry | Phishing, Weak passwords, Malware, Data breach, Insider threats, Ransomware, Other, None |
| `personal_data_breach` | Boolean | Ever experienced personal data breach | Yes, No, Unsure |
| `company_breach_awareness` | Boolean | Company experienced breach | Yes, No, Unsure |
| `security_tools_familiarity` | Integer | Number of security tools familiar with | 0-10+ |

### Behavioral Patterns

| Variable Name | Type | Description | Values/Range |
|--------------|------|-------------|--------------|
| `software_update_frequency` | Categorical | How often updates software | Never, Rarely, Sometimes, Often, Immediately |
| `antivirus_usage` | Boolean | Uses antivirus software | Yes, No |
| `social_media_privacy` | Categorical | Social media privacy settings | Public, Mixed, Private, No social media |
| `data_backup_frequency` | Categorical | How often backs up data | Never, Rarely, Monthly, Weekly, Daily |
| `device_security` | Boolean | Uses device lock/password | Yes, No |

## Data Files

### raw/survey_responses_anonymized.csv
- Original survey responses with PII removed
- 2,000 rows (one per respondent)
- Contains all raw response values

### processed/cleaned_data.csv
- Cleaned data with standardized values
- Missing values handled
- Outliers addressed
- Ready for statistical analysis

### processed/analysis_ready_data.csv
- Further processed with derived variables
- Categorical variables encoded
- Grouped data for specific analyses
- Tech vs Non-Tech comparisons prepared

## Usage Guidelines

1. **Citation Required**: Always cite this dataset when used in publications
2. **No Re-identification**: Do not attempt to re-identify participants
3. **Ethical Use**: Use data only for legitimate research purposes
4. **Derivative Works**: Clearly document any modifications to the dataset
5. **Share Alike**: Derived datasets should maintain same privacy standards

## Data Quality Notes

- **Missing Data**: Approximately 2-5% missing values across variables
- **Survey Completion**: All respondents completed at least 90% of questions
- **Data Validation**: Responses were validated for consistency and logical errors
- **Duplicate Removal**: Duplicate submissions were identified and removed

## Access and Availability

The raw anonymized data is available in this repository. For access to additional data or clarification on variables, please contact:
- Abhishek Chautala: abhishek00221202022@msijanakpuri.com
- Harjendar Singh Jatin: harjendersingh@msijanakpuri.com

## Updates

- **v1.0.0** (January 2025): Initial release of anonymized dataset

---

**Note**: This data is released under CC BY 4.0 license. You are free to share and adapt the material with appropriate attribution.