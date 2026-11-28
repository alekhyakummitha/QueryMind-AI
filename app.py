
import time
import streamlit as st
import pandas as pd

from llm import generate_sql
from validator import validate_sql
from query import execute_query
from schema import get_database_schema
from visualizer import visualize_data


st.set_page_config(
    page_title="QueryMind AI",
    page_icon="🧠",
    layout="wide"
)

# Session state

if "question" not in st.session_state:
    st.session_state.question = ""

if "response" not in st.session_state:
    st.session_state.response = None


# Sidebar

with st.sidebar:

    st.header("Explore QueryMind")

    st.subheader("Example Questions")

    examples = [
        "Show all products",
        "Show revenue by product",
        "Which customer spent the most money?",
        "How many units were sold?",
        "Show average product price",
        "Show customers by city"
    ]

    for example in examples:

        if st.button(example):
            st.session_state.question = example

    st.divider()

    with st.expander("Database Schema"):
        st.code(
            get_database_schema(),
            language="sql"
        )

    st.divider()

    st.caption(
        "Powered by Python, SQLite, "
        "Groq, SQLGlot and Streamlit."
    )


# Main dashboard

st.title("🧠 QueryMind AI")

st.subheader("Intelligent Database Assistant")

st.write(
    "Explore your database using natural language."
)

customer_count = execute_query(
    "SELECT COUNT(*) FROM customers"
)[0][0]

product_count = execute_query(
    "SELECT COUNT(*) FROM products"
)[0][0]

revenue = execute_query("""
    SELECT COALESCE(
        SUM(o.quantity * p.price), 0
    )
    FROM orders o
    JOIN products p
    ON o.product_id = p.product_id
""")[0][0]

col1, col2, col3 = st.columns(3)

col1.metric("Customers", customer_count)
col2.metric("Products", product_count)
col3.metric("Revenue", f"${revenue:,.2f}")

st.divider()


# Question input

question = st.text_input(
    "Ask your database",
    key="question",
    placeholder="Enter your question..."
)


# AI query generation

if st.button(
    "Generate & Execute SQL",
    type="primary"
):

    st.session_state.response = None

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            start_time = time.perf_counter()

            with st.spinner("Analyzing your question..."):
                sql_query = generate_sql(question)

            if validate_sql(sql_query):

                columns, results = execute_query(
                    sql_query,
                    include_columns=True
                )

                elapsed_time = (
                    time.perf_counter() - start_time
                )

                dataframe = pd.DataFrame(
                    results,
                    columns=columns
                )

                st.session_state.response = {
                    "question": question,
                    "sql": sql_query,
                    "data": dataframe,
                    "time": elapsed_time
                }

            else:

                st.code(sql_query, language="sql")

                st.error(
                    "Invalid or unsafe SQL query."
                )

        except Exception as error:

            st.error(
                f"Application error: {error}"
            )


# Display saved results

response = st.session_state.response

if response is not None:

    st.caption(
        f"Results for: {response['question']}"
    )

    st.subheader("Generated SQL")

    st.code(
        response["sql"],
        language="sql"
    )

    st.success("SQL validation passed.")

    dataframe = response["data"]

    st.caption(
        f"Total processing time: "
        f"{response['time']:.2f} seconds"
    )

    if dataframe.empty:

        st.info("No records found.")

    else:

        st.subheader("Query Results")

        st.dataframe(dataframe)

        st.caption(
            f"{len(dataframe)} record(s) returned."
        )

        visualize_data(dataframe)

        csv_data = dataframe.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Results as CSV",
            data=csv_data,
            file_name="querymind_results.csv",
            mime="text/csv"
        )
