# Python QA Automation Project

## Overview

This is a beginner-friendly Python test automation project created to practice software quality assurance (QA) and automated testing using Pytest.

The project demonstrates how to write, organize, and execute automated tests for common software functionality.

## Technologies Used

- Python
- Pytest
- Git
- GitHub
- Visual Studio Code

## Features Tested

### 1. Login Functionality
- Successful login with valid credentials
- Login with an incorrect password
- Login with an incorrect username
- Login with empty credentials
- Multiple login scenarios using Pytest parameterization

### 2. Bank Account Functionality
- Deposit functionality
- Withdrawal functionality

## Project Structure

```text
python-qa-automation/
├── login.py
├── test_login.py
├── test_bank_account.py
├── .gitignore
└── README.md
```

## How to Run the Tests

**1. Clone the repository**

```bash
git clone https://github.com/ReemMegahed/python-qa-automation.git
```

**2. Open the project directory**

```bash
cd python-qa-automation
```

**3. Install Pytest**

```bash
python -m pip install pytest
```

**4. Run the tests**

```bash
python -m pytest -v
```

## Test Results

The initial test suite contains 10 automated tests.

**Latest locally confirmed run: 10 passed, 0 failed.**

## Future Improvements

- Add more test cases and edge cases
- Learn and implement Pytest fixtures
- Introduce API testing
- Improve test reporting
- Set up GitHub Actions for automated test execution

## Author

Reem Megahed

Computer Science MSc graduate | Software Engineering and Quality Assurance
