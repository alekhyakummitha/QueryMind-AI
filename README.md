
# QueryMind AI

An Agentic AI-powered database analytics platform that enables users to interact with structured datasets using natural language.

QueryMind AI combines natural language processing, secure SQL generation, retrieval-augmented generation (RAG), dynamic tool selection, automated ETL pipelines, and REST APIs to simplify data analysis.

## Key Features

- Natural language to SQL generation using Groq LLM
- Agentic query correction with up to three attempts
- Dynamic AI tool selection
- Retrieval-augmented generation using TF-IDF and cosine similarity
- Model Context Protocol (MCP) server integration
- Secure, read-only SQL execution
- Multi-database analytics
- Real-world e-commerce ETL pipeline
- CSV and Excel dataset uploads
- Live weather API integration
- Automated weather ingestion every 15 minutes
- Interactive Streamlit dashboard
- Automatic data visualization
- Downloadable query results
- FastAPI REST endpoints
- Docker Compose containerization
- Automated regression and security testing

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Artificial Intelligence | Groq LLM, Agentic AI, RAG |
| Retrieval | Scikit-learn, TF-IDF, Cosine Similarity |
| AI Integration | Model Context Protocol |
| Backend | FastAPI, Uvicorn |
| Frontend | Streamlit |
| Database | SQLite |
| Data Engineering | Pandas, ETL, OpenPyXL |
| Security | SQLGlot, SQLite Authorizer |
| Automation | Schedule, Logging |
| Containerization | Docker, Docker Compose |
| Testing | Unittest, HTTPX |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Dashboard]
    C[External Client] --> D[FastAPI]
    E[MCP Client] --> F[MCP Server]

    B --> G[AI Tool Router]
    D --> G

    G --> H[SQL Agent]
    G --> I[Schema Inspection]
    G --> J[Database Summary]

    H --> K[RAG Knowledge Retrieval]
    K --> L[Groq LLM]
    L --> M[SQL Validator]
    M --> N[Read-Only Query Engine]

    F --> M
    F --> K
    F --> I
    F --> J

    N --> O[SQLite Databases]

    P[Olist CSV Dataset] --> Q[ETL Pipeline]
    Q --> O

    R[Open-Meteo API] --> S[Weather ETL]
    T[Scheduler] --> S
    S --> O

    U[CSV and Excel Uploads] --> V[Session Database]
    V --> N
```

## Supported Datasets

### Sample E-commerce Database

A relational database containing customers, products, and orders for demonstrating SQL analytics.

### Brazilian E-commerce Dataset

Real-world historical e-commerce data provided by Olist.

- Approximately 1.28 million records across nine tables
- Customer analytics
- Product analytics
- Sales and revenue analysis
- Payment analysis
- Delivery performance
- Customer review analysis

Dataset:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

### Weather Database

Weather observations retrieved from the Open-Meteo API for five US cities.

- Temperature
- Humidity
- Wind speed
- Precipitation
- Observation timestamps
- Scheduled data ingestion

API:
https://open-meteo.com/

### Custom Datasets

Users can upload CSV and XLSX files and perform natural language analytics using temporary session-specific databases.

## Agentic AI Workflow

1. Receive a natural language question.
2. Select an appropriate analytics tool.
3. Retrieve relevant database knowledge.
4. Generate a SQL query using the LLM.
5. Validate SQL syntax and security.
6. Execute the query using a read-only connection.
7. Retry failed queries when appropriate.
8. Display results and execution history.

## RAG Implementation

QueryMind AI uses a domain-specific knowledge base containing business rules, database relationships, metric definitions, and analytical constraints.

Relevant documents are retrieved using TF-IDF vectorization and cosine similarity before SQL generation.

This provides additional context for interpreting business questions.

## MCP Integration

The MCP server exposes the following tools:

- list_databases
- inspect_schema
- summarize_database
- run_read_only_query
- search_business_knowledge

The server communicates using the standard input/output transport.

## REST API

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application information |
| GET | /health | Service health |
| GET | /databases | Supported databases |
| GET | /schema/{database} | Database schema |
| GET | /summary/{database} | Database summary |
| POST | /ask | Natural language analytics |
| POST | /query | Secure SQL execution |
| POST | /knowledge/search | Knowledge retrieval |

Interactive API documentation:

http://localhost:8000/docs

## Security

- Read-only database connections
- SQL abstract syntax tree validation
- Table allowlisting
- SQLite authorization controls
- SQL function restrictions
- Query execution time limits
- Result size limits
- Multiple-statement rejection
- Environment-based API key management
- File upload size restrictions

## Local Installation

Clone the repository:

```bash
git clone https://github.com/alekhyakummitha/QueryMind-AI.git
cd QueryMind-AI
```

Create a Python 3.12 virtual environment:

```powershell
py -3.12 -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_api_key_here
```

Never commit real API keys.

Initialize the sample database:

```powershell
.\.venv\Scripts\python.exe database.py
```

Download and extract the nine Olist CSV files into the `data` directory.

Run the ETL pipeline:

```powershell
.\.venv\Scripts\python.exe etl.py
```

Optimize the Olist database:

```powershell
.\.venv\Scripts\python.exe optimize_database.py
```

Initialize weather data:

```powershell
.\.venv\Scripts\python.exe weather_etl.py
```

Start Streamlit:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Start FastAPI in a separate terminal:

```powershell
.\.venv\Scripts\python.exe -m uvicorn api:app --host 127.0.0.1 --port 8000
```

Start the scheduler in a separate terminal:

```powershell
.\.venv\Scripts\python.exe scheduler.py
```

## Docker Deployment

Initialize the three SQLite databases and configure the `.env` file before starting Docker.

Build and start the services:

```bash
docker compose up -d --build
```

Check container status:

```bash
docker compose ps
```

Application URLs:

- Streamlit: http://localhost:8501
- FastAPI: http://localhost:8000/docs

View scheduler logs:

```bash
docker compose logs scheduler
```

Stop containers:

```bash
docker compose down
```

## Automated Testing

The test suite contains 53 automated test cases covering:

| Test Category | Test Cases |
|---|---:|
| SQL Security | 13 |
| Multi-Database | 8 |
| File Upload | 2 |
| Agentic AI | 6 |
| RAG Retrieval | 6 |
| MCP Tools | 7 |
| FastAPI | 11 |
| Total | 53 |

Run tests locally:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -v
```

Run tests inside Docker:

```bash
docker compose exec backend python -m unittest discover -v
```

## Screenshots

### Application Dashboard

![Dashboard](screenshots/dashboard.png)

### AI Query Results

![Query Results](screenshots/query_results.png)

### Data Visualization

![Visualization](screenshots/visualization.png)

### Automated Testing

![Automated Tests](screenshots/all_tests.png)

### MCP Integration

![MCP Tools](screenshots/mcp_tools.png)

### FastAPI Documentation

![FastAPI](screenshots/fastapi_docs.png)

### Docker Containers

![Docker Containers](screenshots/docker_containers.png)

### Docker Testing

![Docker Testing](screenshots/docker_tests.png)

## Current Limitations

- SQLite is used for local analytics.
- Olist contains historical rather than live transaction data.
- Weather data updates require an active scheduler or manual refresh.
- LLM-generated queries may require correction.
- RAG uses lexical retrieval rather than neural embeddings.
- Authentication and production-level access controls are not implemented.
- Uploaded datasets are available through the Streamlit session.
- Automated tests do not guarantee complete LLM accuracy or security.
- Docker configuration is intended for local development.

## Future Enhancements

- PostgreSQL integration
- Semantic vector search
- Multi-step agent orchestration
- User authentication
- Role-based access control
- Cloud deployment
- CI/CD pipelines
- Production monitoring

## Author

Alekhya Kummitha

Master of Science in Computer Science

Montclair State University

GitHub: https://github.com/alekhyakummitha
