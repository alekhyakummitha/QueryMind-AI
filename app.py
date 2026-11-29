
import streamlit as st
import pandas as pd

from router import run_smart_agent
from query import execute_query
from schema import get_database_schema
from visualizer import visualize_data
from file_upload import process_uploaded_file

from upload_database import (
    create_upload_database,
    delete_upload_database
)

from weather_etl import (
    run_etl,
    initialize_database
)


# Page configuration

st.set_page_config(
    page_title="QueryMind AI",
    page_icon="🧠",
    layout="wide"
)


# Available databases

DATABASE_LABELS = {
    "sample": "Sample E-Commerce Database",
    "olist": "Real-World Olist E-Commerce",
    "uploaded": "Upload Your Own Dataset",
    "weather": "Live Weather Analytics"
}


# Example questions

EXAMPLES = {
    "sample": [
        "Show all products",
        "Show revenue by product",
        "Which customer spent the most money?",
        "How many units were sold?",
        "Show average product price",
        "What tables and columns are available?",
        "How many records are in each table?"
    ],

    "olist": [
        "Show monthly merchandise revenue",
        "Show the top 10 product categories by revenue",
        "Which cities have the most unique customers?",
        "Show the distribution of review scores",
        "What is the average delivery time?",
        "Which payment methods are most popular?",
        "Show orders by status",
        "Show the top 10 sellers by revenue",
        "What tables are available?",
        "How many records are in each table?"
    ],

    "uploaded": [
        "How many records are there?",
        "Show the first 10 records",
        "Summarize the numeric columns",
        "What columns are available?"
    ],

    "weather": [
        "Which city has the highest latest temperature?",
        "Compare the latest temperatures across cities",
        "Which city has the highest latest humidity?",
        "Show the latest wind speed for each city",
        "Show temperature history for Jersey City",
        "When was the weather data last updated?"
    ]
}


# Initialize session state

if "question" not in st.session_state:
    st.session_state.question = ""

if "response" not in st.session_state:
    st.session_state.response = None

if "uploaded_database_path" not in st.session_state:
    st.session_state.uploaded_database_path = None

if "uploaded_filename" not in st.session_state:
    st.session_state.uploaded_filename = None


def reset_response():

    st.session_state.question = ""

    st.session_state.response = None


# Database metrics

def get_metrics(database):

    def scalar(sql):

        return execute_query(
            sql,
            database=database
        )[0][0]


    if database == "weather":

        cities = scalar(
            "SELECT COUNT(DISTINCT city) FROM weather"
        )

        records = scalar(
            "SELECT COUNT(*) FROM weather"
        )

        latest_update = scalar(
            "SELECT MAX(fetched_at) FROM weather"
        )

        average_temperature = scalar("""
            SELECT AVG(w.temperature_c)
            FROM weather w
            WHERE w.observation_time = (
                SELECT MAX(w2.observation_time)
                FROM weather w2
                WHERE w2.city = w.city
            )
        """)

        temperature = (
            f"{average_temperature:.1f} °C"
            if average_temperature is not None
            else "N/A"
        )

        updated = (
            latest_update[:16].replace("T", " ") + " UTC"
            if latest_update
            else "Not updated"
        )

        return [
            ("Cities", f"{cities:,}"),
            ("Weather Records", f"{records:,}"),
            ("Avg. Latest Temperature", temperature),
            ("Last Stored Update", updated)
        ]


    if database == "uploaded":

        records = scalar(
            "SELECT COUNT(*) FROM uploaded_data"
        )

        columns, _ = execute_query(
            "SELECT * FROM uploaded_data LIMIT 0",
            include_columns=True,
            database="uploaded"
        )

        return [
            ("Records", f"{records:,}"),
            ("Columns", f"{len(columns):,}"),
            ("Tables", "1")
        ]


    if database == "sample":

        customers = scalar(
            "SELECT COUNT(*) FROM customers"
        )

        products = scalar(
            "SELECT COUNT(*) FROM products"
        )

        revenue = scalar("""
            SELECT COALESCE(
                SUM(o.quantity * p.price), 0
            )
            FROM orders o
            JOIN products p
            ON o.product_id = p.product_id
        """)

        return [
            ("Customers", f"{customers:,}"),
            ("Products", f"{products:,}"),
            ("Revenue", f"${revenue:,.2f}")
        ]


    customers = scalar("""
        SELECT COUNT(DISTINCT customer_unique_id)
        FROM customers
    """)

    orders = scalar(
        "SELECT COUNT(*) FROM orders"
    )

    products = scalar(
        "SELECT COUNT(*) FROM products"
    )

    revenue = scalar("""
        SELECT COALESCE(SUM(price), 0)
        FROM order_items
    """)

    return [
        ("Unique Customers", f"{customers:,}"),
        ("Orders", f"{orders:,}"),
        ("Products", f"{products:,}"),
        ("Merchandise Value", f"R$ {revenue:,.2f}")
    ]


# Sidebar

with st.sidebar:

    st.header("Explore QueryMind")

    database = st.selectbox(
        "Select Database",
        options=list(DATABASE_LABELS.keys()),
        format_func=lambda value: DATABASE_LABELS[value],
        key="selected_database",
        on_change=reset_response
    )


    # Weather data integration

    if database == "weather":

        st.divider()

        st.subheader("Weather Data")

        try:

            initialize_database()

        except Exception as error:

            st.error(f"Weather database error: {error}")

            st.stop()

        if st.button(
            "Refresh Live Data",
            use_container_width=True
        ):

            try:

                with st.spinner(
                    "Fetching latest weather data..."
                ):

                    run_etl()

                reset_response()

                st.info(
                    "Refresh attempt completed. "
                    "Check the terminal for ETL results."
                )

            except Exception as error:

                st.error(f"Refresh failed: {error}")

        st.caption("Source: Open-Meteo API")

        st.caption(
            "Weather estimates are collected through "
            "manual refresh or the running scheduler."
        )


    # CSV and Excel upload

    if database == "uploaded":

        st.divider()

        st.subheader("Upload Dataset")

        uploaded_file = st.file_uploader(
            "Choose a CSV or Excel file",
            type=["csv", "xlsx"]
        )

        st.caption("Maximum file size: 10 MB")

        st.caption(
            "Maximum 100,000 rows and 100 columns."
        )

        st.warning(
            "Use non-sensitive data. Column names "
            "and questions are sent to the AI provider."
        )

        if st.button("Process Dataset"):

            if uploaded_file is None:

                st.warning("Please select a file.")

            else:

                try:

                    with st.spinner(
                        "Processing your dataset..."
                    ):

                        dataframe = process_uploaded_file(
                            uploaded_file
                        )

                        new_path = create_upload_database(
                            dataframe
                        )

                        old_path = st.session_state.get(
                            "uploaded_database_path"
                        )

                        st.session_state.uploaded_database_path = (
                            str(new_path)
                        )

                        st.session_state.uploaded_filename = (
                            uploaded_file.name
                        )

                        reset_response()

                        if old_path:

                            try:

                                delete_upload_database(
                                    old_path
                                )

                            except OSError:

                                st.warning(
                                    "Previous dataset cleanup failed."
                                )

                    st.success(
                        "Dataset loaded successfully!"
                    )

                except Exception as error:

                    st.error(f"Upload error: {error}")


        if st.session_state.get(
            "uploaded_database_path"
        ):

            st.caption(
                "Current dataset: "
                + st.session_state.uploaded_filename
            )

            if st.button("Remove Dataset"):

                try:

                    delete_upload_database(
                        st.session_state.uploaded_database_path
                    )

                    st.session_state.uploaded_database_path = None

                    st.session_state.uploaded_filename = None

                    reset_response()

                    st.rerun()

                except Exception as error:

                    st.error(f"Cleanup error: {error}")


    # Example questions

    st.divider()

    st.subheader("Example Questions")

    for example in EXAMPLES[database]:

        if st.button(example):

            st.session_state.question = example

            st.session_state.response = None


    # Database schema

    st.divider()

    with st.expander("Database Schema"):

        if (
            database == "uploaded"
            and not st.session_state.get(
                "uploaded_database_path"
            )
        ):

            st.info("Upload a dataset first.")

        else:

            try:

                st.code(
                    get_database_schema(database),
                    language="sql"
                )

            except Exception as error:

                st.error(str(error))


    # Available AI tools

    st.divider()

    with st.expander("Available AI Tools"):

        st.markdown("""
        **SQL Query Tool**

        Generates, validates and executes SQL queries.

        **Schema Inspection Tool**

        Inspects database tables and columns.

        **Database Summary Tool**

        Calculates record counts for available tables.
        """)


    st.divider()

    st.caption(
        "Powered by Python, SQLite, Groq, SQLGlot, "
        "Pandas, Openpyxl, Requests and Streamlit."
    )


# Main dashboard

st.title("🧠 QueryMind AI")

st.subheader(
    "Agentic AI Business Intelligence Assistant"
)

st.write(
    "Explore databases using natural language "
    "with intelligent tool selection and "
    "self-correcting SQL generation."
)


# Selected database information

if database == "olist":

    st.info(
        "Exploring historical Brazilian e-commerce "
        "data from Olist (2016–2018). "
        "Monetary values are in BRL."
    )

elif database == "uploaded":

    if not st.session_state.get(
        "uploaded_database_path"
    ):

        st.info(
            "Upload a CSV or Excel dataset "
            "using the sidebar to get started."
        )

        st.stop()

    st.info(
        "Exploring your uploaded dataset: "
        + st.session_state.uploaded_filename
    )

elif database == "weather":

    st.info(
        "Explore weather estimates from Open-Meteo. "
        "Use Refresh Live Data to retrieve the "
        "latest available information."
    )

else:

    st.info(
        "Exploring the sample e-commerce database."
    )


# Display database metrics

try:

    metrics = get_metrics(database)

    metric_columns = st.columns(len(metrics))

    for column, metric in zip(
        metric_columns,
        metrics
    ):

        label, value = metric

        column.metric(label, value)

except Exception as error:

    st.error(f"Database error: {error}")

    st.stop()


# Check weather records

if database == "weather":

    weather_count = execute_query(
        "SELECT COUNT(*) FROM weather",
        database="weather"
    )[0][0]

    if weather_count == 0:

        st.warning(
            "No weather records available yet. "
            "Click Refresh Live Data to collect data."
        )

        st.stop()


# User question

st.divider()

question = st.text_input(
    "Ask your database",
    key="question",
    placeholder="Ask a question about your data..."
)


# Smart AI agent execution

if st.button(
    "Run AI Agent",
    type="primary"
):

    st.session_state.response = None

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner(
                "AI agent is selecting and executing a tool..."
            ):

                output = run_smart_agent(
                    question,
                    database
                )

            st.session_state.response = {
                "question": question,
                "database": database,
                "selected_tool": output["selected_tool"],
                "result": output["result"]
            }

        except Exception as error:

            st.error(f"Agent error: {error}")


# Display stored results

response = st.session_state.response

if (
    response is not None
    and response["database"] == database
):

    selected_tool = response["selected_tool"]

    result = response["result"]

    st.divider()

    st.caption(
        f"Results for: {response['question']}"
    )

    TOOL_LABELS = {
        "sql_query": "SQL Query Tool",
        "schema_inspection": "Schema Inspection Tool",
        "database_summary": "Database Summary Tool"
    }

    st.info(
        "Selected AI Tool: "
        + TOOL_LABELS.get(
            selected_tool,
            selected_tool
        )
    )


    # Schema inspection results

    if selected_tool == "schema_inspection":

        st.subheader("Database Structure")

        st.code(
            result["schema"],
            language="sql"
        )


    # Database summary results

    elif selected_tool == "database_summary":

        st.subheader("Database Summary")

        st.metric(
            "Total Tables",
            result["total_tables"]
        )

        summary_dataframe = pd.DataFrame(
            result["summary"]
        )

        st.dataframe(summary_dataframe)

        visualize_data(summary_dataframe)

        st.download_button(
            label="Download Database Summary",
            data=summary_dataframe.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="database_summary.csv",
            mime="text/csv"
        )


    # SQL query results

    elif selected_tool == "sql_query":

        if result["success"]:

            st.subheader("Generated SQL")

            st.code(
                result["sql"],
                language="sql"
            )

            st.success("SQL validation passed.")

            dataframe = pd.DataFrame(
                result["results"],
                columns=result["columns"]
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
                    file_name=(
                        f"querymind_{database}_results.csv"
                    ),
                    mime="text/csv"
                )

        else:

            st.error(result["message"])


        # AI agent performance

        st.divider()

        st.subheader("AI Agent Performance")

        attempts = result["attempts"]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Attempts",
            len(attempts)
        )

        col2.metric(
            "Retries",
            max(0, len(attempts) - 1)
        )

        col3.metric(
            "Final Status",
            "Success" if result["success"] else "Failed"
        )

        col4.metric(
            "SQL Agent Time",
            f"{result['execution_time']:.2f}s"
        )


        # Agent execution history

        with st.expander(
            "Agent Execution History"
        ):

            for attempt in attempts:

                st.markdown(
                    f"**Attempt {attempt['attempt']}**"
                )

                st.code(
                    attempt["sql"],
                    language="sql"
                )

                if attempt["status"] == "success":

                    st.success(
                        "Query executed successfully."
                    )

                else:

                    st.warning(
                        attempt.get(
                            "feedback",
                            attempt["status"]
                        )
                    )


# Footer

st.divider()

st.caption(
    "QueryMind AI | Intelligent Database Analytics | "
    "Agentic AI | Secure SQL Execution"
)
