# Edge Deploy QA Kit

A QA verification toolkit built to simulate release validation for edge devices across mixed environments.  
This project demonstrates how a QA Engineer can verify release compatibility, simulate rollout readiness, generate structured reports, and support test automation using **Python, pytest, Bash, and PowerShell**.

## Why this project matters

Edge Deploy QA Kit was designed to reflect the kind of work involved in **release testing, validation, automation support, and systems-oriented QA**.

This project simulates a more realistic QA scenario where a release must be checked against a fleet of devices with different:

- operating systems
- hardware profiles
- memory/disk requirements
- policy restrictions
- rollout readiness conditions

This makes the project especially relevant for QA roles involving **complex hardware-software style systems**, **cross-platform environments**, and **release qualification workflows**.

This project was intentionally built to align with responsibilities commonly found in systems-focused QA roles, including:

- preparing and executing a QA validation workflow
- verifying releases against defined requirements
- identifying incompatible or blocked devices before rollout
- generating clear QA evidence and structured reports
- supporting automation with Python and command-line scripts
- showing familiarity with Windows and Linux/Ubuntu-style tooling
- demonstrating strong documentation and written communication

## Key skills demonstrated

- QA test planning and release verification
- requirements-based testing
- manual and automation-supported validation
- bug/regression thinking
- Python scripting
- Bash scripting
- PowerShell scripting
- Windows and Linux/Ubuntu workflow familiarity
- JSON-based input/output validation
- report generation and QA documentation
- attention to detail and systems thinking

## Project overview

This toolkit reads:

- a **device inventory**
- a **release manifest**

It then checks whether devices are eligible for rollout based on release requirements such as:

- supported models
- supported operating systems
- minimum RAM
- minimum disk
- required network ports
- deployment policy blocks

The project produces machine-readable and human-readable QA outputs such as:

- JSON verification reports
- rollout simulation reports
- Markdown summary reports

## Tech stack

- **Python 3.11**
- **pytest**
- **Bash**
- **PowerShell**
- **JSON**
- **GitHub Actions**

## Folder structure

```text
edge-deploy-qa-kit/
├── edge_deploy_qa/
│   ├── __init__.py
│   ├── cli.py
│   ├── loader.py
│   ├── models.py
│   ├── reporting.py
│   ├── rollout.py
│   └── verifier.py
├── docs/
│   ├── agile-sprint-notes.md
│   ├── bug-reports/
│   ├── defect-validation-log.md
│   ├── release-checklist.md
│   ├── requirements.md
│   ├── test-cases.md
│   └── test-plan.md
├── inventory/
│   └── devices.json
├── releases/
│   └── release_2026_04.json
├── reports/
│   ├── rollout_report.json
│   └── verification_report.md
├── scripts/
│   ├── run_regression.sh
│   ├── simulate_rollout.sh
│   ├── verify_release.ps1
│   └── verify_release.sh
├── tests/
│   ├── conftest.py
│   ├── test_regressions.py
│   ├── test_rollout.py
│   └── test_verifier.py
├── .github/workflows/ci.yml
├── requirements.txt
└── README.md
```
