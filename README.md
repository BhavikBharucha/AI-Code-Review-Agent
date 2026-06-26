# Code Review AI Agent

## Overview

Code Review AI Agent is a FastAPI-based application that performs **static code analysis** and **AI-assisted code review**.

The project is designed to work similarly to GitHub Copilot, CodeRabbit, and SonarQube.

Current Version focuses on **Static Code Analysis** before sending code to an LLM like Google Gemini.

---

# Features

## ✅ Multi File Upload

Upload one or more source code files in a single request.

Supported extensions:

* Python (.py)
* JavaScript (.js)
* PHP (.php)

---

## ✅ Language Detection

Automatically detects programming language using file extension.

Example

| File      | Language   |
| --------- | ---------- |
| test.py   | Python     |
| app.js    | JavaScript |
| index.php | PHP        |

---

## ✅ Syntax Validation

Before performing any analysis, the application validates the syntax.

Python

* Uses Python AST Parser

JavaScript

* Uses Node.js (`node --check`)

PHP

* Uses PHP CLI (`php -l`)

If syntax validation fails, no further analysis is performed.

---

## ✅ Static Code Analysis

Current analyzers include:

### Style Analyzer

Detects:

* TODO comments
* FIXME comments
* print() statements
* console.log() statements
* echo statements (PHP)

---

### Security Analyzer

Detects:

* Hardcoded passwords
* API Keys
* Secrets
* Tokens

---

### Exception Analyzer

Python only

Detects:

```python
except:
    pass
```

---

### Complexity Analyzer

Detects:

* Files larger than 500 lines
* Functions larger than 50 lines

---

## Future Roadmap

### Phase 2

* SQL Injection Detection
* Command Injection Detection
* XSS Detection
* Weak Cryptography Detection

### Phase 3

Gemini AI Review

* Code Smells
* Naming Suggestions
* Refactoring
* Best Practices
* Design Pattern Suggestions

### Phase 4

Repository Review

* ZIP Upload
* Git Repository Review
* HTML Report
* PDF Report
* Dashboard

---

# Project Structure

```
code-review-agent-v2/

app/
│
├── api/
│     review.py
│
├── services/
│     review_service.py
│     language_service.py
│
├── validators/
│     base_validator.py
│     validator_factory.py
│     python_validator.py
│     javascript_validator.py
│     php_validator.py
│
├── analyzers/
│
│     base_analyzer.py
│
│     style/
│         style_analyzer.py
│         exception_analyzer.py
│
│     security/
│         security_analyzer.py
│
│     complexity/
│         complexity_analyzer.py
│
├── prompts/
│
└── main.py
```

---

# Installation

Clone project

```bash
git clone <repository-url>
```

Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Required Software

Python 3.12+

Node.js

PHP (Optional)

---

# Run Application

```bash
uvicorn app.main:app --reload
```

Open Swagger

```
http://localhost:8000/docs
```

---

# API

## POST

```
/review
```

Upload multiple files.

Response

```json
{
  "total_files": 2,
  "results": []
}
```

---

# Testing

## Test Case 1

### TODO Detection

Input

```python
# TODO Remove before production

print("Hello")
```

Expected

* TODO detected
* Debug statement detected

---

## Test Case 2

### Hardcoded Secret

```python
password = "123456"

print(password)
```

Expected

* Hardcoded Secret
* Debug Statement

---

## Test Case 3

### Empty Exception

```python
try:
    test()
except:
    pass
```

Expected

* Empty Exception Block

---

## Test Case 4

### Large Function

Create a function with more than 50 lines.

Expected

* Large Function Warning

---

## Test Case 5

### Large File

Create a file with more than 500 lines.

Expected

* Large File Warning

---

## Test Case 6

### Python Syntax Error

```python
x =
print(x)
```

Expected

Syntax Validation Failed

---

## Test Case 7

### JavaScript Syntax Error

```javascript
const cars = ["BMW"
```

Expected

Syntax Validation Failed

---

## Test Case 8

### JavaScript Debug Statement

```javascript
console.log("Hello");
```

Expected

Debug Statement Warning

---

## Test Case 9

### Multiple File Upload

Upload

```
test.py
test.js
index.php
```

Expected

Each file is analyzed independently and a consolidated JSON response is returned.

---

# Current Limitations

* Java, Go, C#, TypeScript validators are not implemented yet.
* Security analysis is rule-based.
* No database storage.
* No report generation.
* No Git repository integration.

---

# Tech Stack

* Python
* FastAPI
* AST
* Node.js
* PHP CLI
* Google Gemini (Upcoming)
* Regex-based Static Analysis

---

# Author

Bhavik Bharucha

---

# License

MIT License