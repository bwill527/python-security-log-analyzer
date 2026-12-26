# Python Security Log Analyzer
[![Python Security Pipeline](https://github.com/bwill527/python-security-log-analyzer/actions/workflows/python-security.yml/badge.svg)](https://github.com/bwill527/python-security-log-analyzer/actions/workflows/python-security.yml)
## Security Operations Dashboard

![Python Security Log Analyzer Dashboard](images/dashboard.png)
## Project Overview

A Python-based cybersecurity application designed to
analyze simulated security logs, detect suspicious
login activity, visualize security events, and
generate downloadable JSON security reports.

This project demonstrates Software Development,
Software Quality Engineering, and DevSecOps practices.

## Key Features

- Security log processing using Pandas
- Rule-based suspicious IP detection
- Flask security operations dashboard
- Interactive Plotly visualizations
- Downloadable JSON security reports
- Automated functional and boundary testing
- Web application integration testing
- Automated CI security pipeline

## Technologies Used

- Python 3.14
- Pandas
- Flask
- Plotly
- HTML5 and CSS3
- Pytest
- Ruff
- Bandit
- pip-audit
- Gitleaks
- Docker
- GitHub Actions
- Linux and WSL 2

## Security Analysis Results

| Metric | Result |
|---|---:|
| Total security events | 12 |
| Successful events | 5 |
| Failed login attempts | 7 |
| Suspicious IP addresses | 1 |

The detection engine flags IP addresses with three
or more failed login attempts across the dataset.

## Vulnerability Remediation

An initial dependency audit identified a vulnerability
in Pillow 13.0.0 (CVE-2026-137940).

An attempted package upgrade did not resolve the finding.

Matplotlib and Streamlit were replaced with Plotly
and Flask, allowing the vulnerable dependency
to be removed.

Post-remediation scanning detected zero known
dependency vulnerabilities.

## Software Quality and Security Results

| Assessment | Result |
|---|---|
| Functional tests | 4 passed |
| Boundary value tests | 3 passed |
| Integration tests | 3 passed |
| Total automated tests | 10 passed |
| Test pass rate | 100% |
| Ruff linting | Passed |
| Ruff formatting | Passed |
| Bandit SAST | 0 findings |
| Dependency vulnerability audit | 0 findings |
| Gitleaks staged-change scan | No leaks detected |

## Continuous Integration

GitHub Actions is configured to automate dependency
installation, code quality checks, regression testing,
static security scanning, dependency auditing,
secret detection, and report artifact generation.

## Running the Application

Create and activate a Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt

Start the application:

    python app.py

Open http://127.0.0.1:5000 in a web browser.

## Running Automated Tests

    python -m pytest -v

## Skills Demonstrated

- Python software development
- Security event analysis
- Vulnerability remediation
- Software composition analysis (SCA)
- Static application security testing (SAST)
- Boundary value analysis
- API and integration testing
- Regression testing
- Secret detection
- CI security automation
- Security reporting

## Project Limitations

This application uses simulated security data and
educational detection rules. It is not a production
SIEM platform.

Detection is based on aggregate failed login counts,
not a time-windowed analysis. Flagged activity does
not confirm an actual attack.

Security scan results reflect findings at the time
of assessment and do not guarantee complete security.

## Author

Brandon Williams

Bachelor of Applied Technology in Software Development
- Dallas College

Career Focus: DevSecOps Engineering and Software
Quality Engineering