# Demoblaze – QA Automation Project

## 1. Project Overview

This project focuses on testing the [Demoblaze](https://www.demoblaze.com/) e-commerce website using Python, Playwright, and Pytest.

The objective is to practice real-world QA automation activities, identify application defects, validate important user workflows, and document test results.

## 2. Application Under Test

**Website:** https://www.demoblaze.com/

**Application Type:** E-commerce website

**Testing Approach:** Manual Testing + Automation Testing

## 3. Tech Stack

- **Language:** Python
- **Automation Tool:** Playwright
- **Testing Framework:** Pytest
- **Browser:** Chromium
- **Test Data:** CSV
- **Version Control:** Git and GitHub

## 4. Testing Scope

The following application areas are covered:

| Module | Testing Coverage |
|---|---|
| Authentication | Login and signup functionality |
| Product Catalog | Product listing and category selection |
| Shopping Cart | Adding products and cart validation |
| Checkout | Order placement and input validation |
| Contact Form | Form submission and validation |
| Navigation | Navbar functionality and mobile layout |
| Responsiveness | UI behavior across different viewport sizes |

## 5. Automation Framework

The project uses the Page Object Model (POM) design pattern to separate page interactions from test cases.

**Project structure:**

```text
Automation-project/
│
├── docs/
│   ├── bug_reports.md
│   ├── BUG-01.jpeg
│   ├── BUG-02.jpeg
│   ├── ...
│   └── Test cases.csv
│
├── pages/
├── tests/
├── conftest.py
├── pyproject.toml
└── README.md
```

## 6. Test Execution

Run the complete test suite:

```bash
uv run pytest
```

Run tests with verbose output:

```bash
uv run pytest -v
```

Run a specific test file:

```bash
uv run pytest tests/test_contact.py -v
```

## 7. Test Documentation

- [Test Cases](docs/Test%20cases.csv)
- [Bug Reports](docs/bug_reports.md)

Screenshots of identified issues are available in the `docs/` directory.

## 8. Defect Reporting

Defects identified during testing are documented with:

- Bug ID and title
- Environment
- Severity and priority
- Steps to reproduce
- Expected result
- Actual result
- Evidence

## 9. Key Learning Outcomes

Through this project, I practised:

- Writing and executing test cases.
- Automating browser interactions using Playwright.
- Using Pytest for test execution and assertions.
- Applying the Page Object Model.
- Handling browser dialogs and dynamic web elements.
- Testing forms, navigation, and e-commerce workflows.
- Validating responsive layouts.
- Identifying, reproducing, and documenting defects.

## 10. Disclaimer

This is an independent QA automation practice project. Testing was performed on the publicly accessible Demoblaze demo application.

[Test Cases](https://docs.google.com/spreadsheets/d/1Ixog8fTwZoTnQf3b0FLGJbXxW3AUF7dXi58_nOYKy1k/edit?pli=1&gid=1471332535#gid=1471332535)

[Bug Reports](docs/bug_reports.md)