# Cybersecurity Risk Assessment & Management System

## Overview

The Cybersecurity Risk Assessment & Management System is an intermediate-level Python cybersecurity project designed to help users identify, evaluate, and manage security risks within an organization.

The system allows users to assess assets, identify threats and vulnerabilities, calculate risk scores using likelihood and impact ratings, and generate professional risk assessment reports.

This project demonstrates practical cybersecurity risk management concepts commonly used by security analysts and risk management teams.

---

## Features

- Asset Management
- Threat Identification
- Vulnerability Assessment
- Risk Score Calculation
- Risk Classification
- JSON Data Storage
- Risk Assessment History
- Professional Report Generation
- Report Export to Text File
- Menu-Driven Interface

---

## Technologies Used

- Python 3
- JSON
- Visual Studio Code
- Git
- GitHub
- Object-Oriented Programming (OOP)

---

## Project Structure

```text
Cybersecurity-Risk-Assessment-System
│
├── main.py
├── asset_manager.py
├── risk_analyzer.py
├── assessment_manager.py
├── report_generator.py
│
├── data/
│   └── assessments.json
│
├── reports/
│   └── cyber_risk_report.txt
│
├── README.md
├── LICENSE
└── requirements.txt
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/faisalboota/cybersecurity-risk-assessment-system.git
```

Navigate to the project directory:

```bash
cd cybersecurity-risk-assessment-system
```

Run the application:

```bash
python main.py
```

---

## Risk Assessment Methodology

The system calculates risk using:

```text
Risk Score = Likelihood × Impact
```

### Likelihood Scale

| Value | Description |
|---------|-------------|
| 1 | Very Low |
| 2 | Low |
| 3 | Medium |
| 4 | High |
| 5 | Very High |

### Impact Scale

| Value | Description |
|---------|-------------|
| 1 | Negligible |
| 2 | Minor |
| 3 | Moderate |
| 4 | Major |
| 5 | Critical |

---

## Risk Classification

| Risk Score | Risk Level |
|------------|------------|
| 1 - 5 | Low |
| 6 - 12 | Medium |
| 13 - 19 | High |
| 20 - 25 | Critical |

---

## Example Assessment

```text
Asset: Student Database

Threat: Data Breach

Vulnerability: Weak Password Policy

Likelihood: 5

Impact: 5

Risk Score: 25

Risk Level: Critical
```

---

## Sample Report Output

```text
CYBERSECURITY RISK ASSESSMENT REPORT

Total Assessments: 10

Critical Risks: 2
High Risks: 3
Medium Risks: 4
Low Risks: 1
```

---

## Skills Demonstrated

- Cybersecurity Risk Assessment
- Risk Management
- Threat Modeling
- Vulnerability Analysis
- Report Generation
- JSON Data Handling
- Python Programming
- Object-Oriented Programming
- Technical Documentation
- Git Version Control
- GitHub Repository Management

---

## Educational Purpose

This project was developed for cybersecurity education and portfolio development purposes.

It demonstrates how organizations identify, evaluate, and manage cybersecurity risks through structured risk assessment processes.

---

## Future Improvements

- Graphical User Interface (GUI)
- PDF Report Export
- Dashboard Analytics
- Risk Visualization Charts
- User Authentication
- Database Integration
- Risk Trend Analysis

---

## Author

**Faisal Boota**

Cybersecurity Student | Python Developer | Security Enthusiast

GitHub: https://github.com/faisalboota

---

## License

This project is licensed under the MIT License.