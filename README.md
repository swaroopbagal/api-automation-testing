# API Automation Testing Framework

A beginner-friendly REST API automation framework using Python, Requests and PyTest.

## Features
- GET, POST, PUT and DELETE request testing
- Positive and negative test cases
- HTTP status-code and JSON response validation
- Reusable API client and PyTest fixtures
- HTML test report support

## Demo API
This project uses [JSONPlaceholder](https://jsonplaceholder.typicode.com), a free fake REST API.
**Important:** POST, PUT and DELETE responses are simulated; changes are not permanently stored.

## Requirements
- Python 3.9+
- Internet connection

## Setup (Windows)
```bash
git clone https://github.com/swaroopbagal/api-automation-testing.git
cd api-automation-testing
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Run all tests
```bash
pytest -v
```

## Generate HTML report
```bash
pytest -v --html=reports/report.html --self-contained-html
```
Create the `reports` folder before running the HTML report command.

## Project structure
```
api-automation-testing/
├── api/
│   ├── __init__.py
│   └── api_client.py
├── tests/
│   ├── __init__.py
│   ├── test_get_posts.py
│   ├── test_create_post.py
│   ├── test_update_post.py
│   └── test_delete_post.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── .gitignore
```

## Test coverage
| Method | Scenario |
|---|---|
| GET | Fetch an existing post and validate response |
| GET | Request an unknown post and validate 404 |
| POST | Create a sample post and validate response |
| PUT | Update a sample post and validate response |
| DELETE | Delete a sample post and validate response |

## Learning outcomes
REST methods, status codes, JSON validation, reusable API utilities, fixtures, assertions and test reporting.

## Disclaimer
This is a learning/demo project, not a production API test suite. Run the tests locally and review results before presenting execution claims.
