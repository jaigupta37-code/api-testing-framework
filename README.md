# API Testing Framework

A beginner-level API Automation Testing Framework built using Python, Pytest, and Requests library.

## Features
- CRUD API Testing
- GET, POST, PUT, DELETE requests
- Reusable API helper methods
- Logging implementation
- HTML test reports
- Pytest framework integration

## Project Structure

api_testing_project/
│
├── reports/
├── tests/
├── utils/
├── requirements.txt
└── README.md

## Technologies Used
- Python
- Pytest
- Requests
- Pytest-HTML

## How to Run Tests

Install dependencies:

pip install -r requirements.txt

Run tests:

pytest -v

Generate HTML report:

pytest -v --html=reports/report.html

## Author
Jai Gupta