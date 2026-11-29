
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from router import run_smart_agent
from schema import get_database_schema
from agent_tools import database_summary_tool
from retriever import retrieve_knowledge
from validator import validate_sql
from query import execute_query


app = FastAPI(
    title="QueryMind AI API",
    description=(
        "Agentic AI database analytics API "
        "with RAG and secure SQL execution."
    ),
    version="1.0.0"
)


DatabaseName = Literal[
    "sample",
    "olist",
    "weather"
]


# Request models

class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )

    database: DatabaseName = "sample"


class SQLRequest(BaseModel):

    sql: str = Field(
        min_length=1,
        max_length=10000
    )

    database: DatabaseName = "sample"


# Home endpoint

@app.get("/")
def home():

    return {
        "application": "QueryMind AI",
        "version": "1.0.0",
        "documentation": "/docs"
    }


# Health check

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "QueryMind AI API"
    }


# Available databases

@app.get("/databases")
def list_databases():

    return {
        "databases": [
            "sample",
            "olist",
            "weather"
        ]
    }


# Database schema

@app.get("/schema/{database}")
def inspect_schema(database: DatabaseName):

    try:

        return {
            "database": database,
            "schema": get_database_schema(database)
        }

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="Database not found."
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Schema retrieval failed."
        )


# Database summary

@app.get("/summary/{database}")
def database_summary(database: DatabaseName):

    try:

        return database_summary_tool(
            "",
            database
        )

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="Database not found."
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Database summary failed."
        )


# AI agent endpoint

@app.post("/ask")
def ask_database(request: QuestionRequest):

    if not request.question.strip():

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:

        return run_smart_agent(
            request.question,
            request.database
        )

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="Database not found."
        )

    except ValueError:

        raise HTTPException(
            status_code=400,
            detail="Unable to process the question."
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="AI agent execution failed."
        )


# Secure SQL execution

@app.post("/query")
def run_sql(request: SQLRequest):

    try:

        if not validate_sql(
            request.sql,
            request.database
        ):

            raise HTTPException(
                status_code=400,
                detail="Invalid or unsafe SQL query."
            )

        columns, results = execute_query(
            request.sql,
            include_columns=True,
            database=request.database
        )

        return {
            "success": True,
            "columns": columns,
            "results": results,
            "record_count": len(results)
        }

    except HTTPException:

        raise

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="Database not found."
        )

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="SQL execution failed."
        )


# RAG knowledge retrieval

@app.post("/knowledge/search")
def search_knowledge(request: QuestionRequest):

    documents = retrieve_knowledge(
        request.question,
        request.database,
        top_k=3
    )

    return {
        "database": request.database,
        "question": request.question,
        "documents": documents
    }
