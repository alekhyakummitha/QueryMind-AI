# QueryMind AI

An intelligent database assistant that converts natural language questions into SQL queries, allowing users to explore relational databases without writing SQL manually.

## Overview

QueryMind AI combines large language models, SQL validation and interactive data visualization to simplify database analytics. Users can ask business-related questions in plain English and receive generated SQL queries, structured results and automatic visualizations.

## Features

- Natural language to SQL generation using Groq LLM API.
- Dynamic database schema extraction.
- Schema-aware prompt engineering.
- AST-based SQL validation using SQLGlot.
- Read-only database execution.
- Table and SQL function allowlisting.
- Query execution timeout and result size limits.
- Interactive Streamlit dashboard.
- Automatic bar chart generation.
- CSV export of query results.
- Session state management.
- Automated security testing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Relational database |
| Groq API | LLM integration |
| GPT-OSS 20B | SQL generation |
| SQLGlot | SQL parsing and validation |
| Pandas | Data processing |
| Streamlit | Interactive web interface |
| Unittest | Automated testing |
| Git | Version control |

## System Architecture

```text
User Question
      |
Streamlit Interface
      |
Schema Extraction
      |
Prompt Engineering
      |
LLM SQL Generation
      |
SQL Validation
      |
Secure Query Execution
      |
Data Processing
      |
Tables, Charts and CSV Export
```

## Database Design

The application uses a sample e-commerce database containing three relational tables:

- Customers
- Products
- Orders

The database uses primary keys, foreign keys and constraints to maintain data integrity.

## Project Structure

```text
QueryMind-AI/
|-- app.py
|-- database.py
|-- schema.py
|-- prompt.py
|-- llm.py
|-- validator.py
|-- query.py
|-- visualizer.py
|-- main.py
|-- test_security.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
```

## Installation

Python 3.12 is recommended.

### 1. Create a virtual environment

```powershell
py -3.12 -m venv .venv
```

### 2. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Configure the API key

Create a `.env` file using `.env.example` as a template.

```text
GROQ_API_KEY=your_api_key_here
```

Obtain an API key from https://console.groq.com.

### 4. Initialize the database

```powershell
.\.venv\Scripts\python.exe database.py
```

### 5. Launch the application

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Example Questions

- Which customer spent the most money?
- Show revenue by product.
- What is the average product price?
- How many units were sold?
- Which product is the most expensive?
- Show customers grouped by city.

## Security

QueryMind AI implements multiple security layers to reduce the risks associated with executing LLM-generated SQL.

These include SQL syntax tree validation, table allowlisting, function restrictions, read-only connections, SQLite authorization callbacks and resource limits.

## Automated Testing

Run the security test suite:

```powershell
.\.venv\Scripts\python.exe -m unittest test_security -v
```

The current test suite contains 13 passing tests covering valid queries, prohibited database modifications, unauthorized access and invalid SQL statements.


## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Natural Language to SQL
![Query Results](screenshots/query_results.png)

### Automatic Data Visualization
![Visualization](screenshots/visualization.png)

### Automated Security Testing
![Security Tests](screenshots/security_tests.png)

## Limitations

- Currently supports SQLite.
- Uses a small synthetic e-commerce dataset.
- LLM-generated SQL may occasionally be incorrect.
- Automatic visualization uses rule-based chart selection.
- Security controls are designed for a prototype rather than production deployment.

## Future Enhancements

- Retrieval-Augmented Generation (RAG).
- Model Context Protocol (MCP) integration.
- Agentic query planning and correction.
- PostgreSQL support.
- FastAPI backend.
- Docker containerization.
- Persistent query history.
- Advanced visualization selection.