# REST API Automation Testing

A Python-based REST API testing project demonstrating structured API checks with **Requests and PyTest**. It covers common HTTP methods, response validation and negative scenarios against a public practice API.

<p>
<img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/Requests-API%20Client-2C8EBB" alt="Requests"/>
<img src="https://img.shields.io/badge/PyTest-Test%20Framework-0A9EDC" alt="PyTest"/>
<img src="https://img.shields.io/badge/REST-API%20Testing-6C5CE7" alt="REST API"/>
</p>

## Project highlights

- GET, POST, PUT and DELETE request coverage
- HTTP status-code assertions
- JSON response-body and field validation
- Positive and negative test scenarios
- Reusable API client and PyTest fixtures
- Optional HTML test reporting

## API under test

The project uses [JSONPlaceholder](https://jsonplaceholder.typicode.com), a public fake REST API for learning and testing.

**Important:** JSONPlaceholder simulates write operations. POST, PUT and DELETE responses do not permanently modify a production database.

## Test coverage

| Method | Example validation |
|---|---|
| GET | Retrieve an existing resource and validate the response |
| GET | Request an unknown resource and validate the not-found response |
| POST | Submit a sample resource and validate the returned representation |
| PUT | Submit an update and validate the response |
| DELETE | Submit a delete request and validate the response |

## Technology stack

| Tool | Purpose |
|---|---|
| Python | Test implementation |
| Requests | HTTP communication |
| PyTest | Test execution, fixtures and assertions |
| pytest-html | Optional HTML report generation |
| GitHub Actions | Automated workflow, if enabled |

## Project structure

```text
api-automation-testing/
├── api/
│   └── api_client.py
├── tests/
│   ├── test_get_posts.py
│   ├── test_create_post.py
│   ├── test_update_post.py
│   └── test_delete_post.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── .gitignore
```

## Setup

Requires Python 3.9+ and an internet connection.

```bash
git clone https://github.com/swaroopbagal/api-automation-testing.git
cd api-automation-testing
python -m venv venv
```

Activate the environment:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Install dependencies and run:

```bash
python -m pip install -r requirements.txt
pytest -v
```

To generate an HTML report, create a `reports` directory first and run:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

## What this project demonstrates

- Building and sending HTTP requests
- Understanding common REST methods and status codes
- Validating response payloads with assertions
- Separating reusable API utilities from test cases
- Organising tests for repeatable execution

## Project status

Practice project against a public demo API. Review the latest workflow run or execute the tests locally to confirm current results. Historical CI results should not be interpreted as a guarantee that every future run will pass.

## Author

**Swaroop Bagal** · MCA Graduate · C-DAC Certified  
[GitHub](https://github.com/swaroopbagal) · [LinkedIn](https://www.linkedin.com/in/swaroop-bagal/) · [Email](mailto:swaroopbagal06@gmail.com)
