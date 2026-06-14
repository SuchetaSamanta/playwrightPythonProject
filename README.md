# Playwright Python Automation Framework

## Overview

This project is a Playwright + Pytest automation framework built using the Page Object Model (POM) design pattern.

The framework supports:

* UI Automation using Playwright
* Page Object Model (POM)
* Data-driven testing using JSON
* Pytest fixtures
* End-to-End Registration and Login flow
* Reusable page classes and utilities

---

## Tech Stack

* Python 3.x
* Playwright
* Pytest

---

## Project Structure

```
playwrightPythonProject
│
├── Data
│   └── registration_data.json
│
├── pages
│   ├── registration_page.py
│   └── login_page.py
│
├── tests
│   └── test_end_to_end.py
│
├── utils
│   ├── config.py
│   └── data_reader.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Features Implemented

### Registration Page

* Enter First Name
* Enter Last Name
* Enter Email
* Enter Phone Number
* Select Occupation
* Select Gender
* Enter Password
* Enter Confirm Password
* Accept Terms & Conditions
* Click Register

### Login Page

* Enter Email
* Enter Password
* Click Login

### End-to-End Flow

1. Register a new user
2. Verify successful registration
3. Navigate to Login page
4. Login using registered credentials
5. Verify successful login

---

## Data Driven Testing

Test data is maintained in:

```
Data/registration_data.json
```

Data is read using:

```
utils/data_reader.py
```

Unique emails and phone numbers are generated dynamically to avoid duplicate user registration issues.

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to project directory:

```bash
cd playwrightPythonProject
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright browsers:

```bash
playwright install
```

---

## Running Tests

Run all tests:

```bash
pytest -v
```

Run a specific test:

```bash
pytest tests/test_end_to_end.py -v
```

Run with detailed logs:

```bash
pytest -v -s
```

---

## Design Pattern

This framework follows the Page Object Model (POM).

Benefits:

* Reusable page methods
* Better maintainability
* Reduced code duplication
* Clear separation between test logic and page actions

---

## Author

Sucheta Samanta
Automation Test Engineer

## Future Enhancements

- Playwright HTML Reports
- CI/CD Integration using GitHub Actions
- Cross-browser execution
- Parallel execution
- API Testing Integration
- Excel Data Provider Support
- Logging and Screenshot Capture
