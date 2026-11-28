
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


DATABASE_LABELS = {
    "sample": "Sample E-Commerce Database",
    "olist": "Real-World Olist E-Commerce"
}


EXAMPLES = {
    "sample": [
        "Show all products",
        "Show revenue by product",
        "Which customer spent the most money?",
        "How many units were sold?",
        "Show average product price"
    ],

    "olist": [
        "Show monthly merchandise revenue",
        "Show the top 10 product categories by revenue",
        "Which cities have the most unique customers?",
        "Show the distribution of review scores",
        "What is the average delivery time?",
        "Which payment methods are most popular?",
        "Show orders by status",
        "Show the top 10 sellers by revenue"
    ]
}


if "question" not in st.session_state:
    st.session_state.question = ""

if "response" not in st.session_state:
    st.session_state.response = None


def reset_response():

    st.session_state.question = ""
    st.session_state.response = None


@st.cache_data(ttl=300)
def get_metrics(database):

    def scalar(sql):

        return execute_query(
            sql,
            database=database
        )[0][0]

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


with st.sidebar:

    st.header("Explore QueryMind")

    database = st.selectbox(
        "Select Database",
        options=list(DATABASE_LABELS.keys()),
        format_func=lambda value: DATABASE_LABELS[value],
        key="selected_database",
        on_change=reset_response
    )

    st.divider()

    st.subheader("Example Questions")

    for example in EXAMPLES[database]:

        if st.button(example):

            st.session_state.question = example
            st.session_state.response = None

    st.divider()

    with st.expander("Database Schema"):

        try:

            st.code(
                get_database_schema(database),
                language="sql"
            )

        except Exception as error:

            st.error(str(error))

    st.divider()

    st.caption(
        "Powered by Python, SQLite, Groq, "
        "SQLGlot, Pandas and Streamlit."
    )


st.title("🧠 QueryMind AI")

st.subheader(
    "AI-Powered Business Intelligence Assistant"
)

st.write(
    "Explore databases using natural language "
    "without writing SQL."
)


if database == "olist":

    st.info(
        "Exploring historical Brazilian e-commerce "
        "data from Olist (2016–2018). "
        "Monetary values are in BRL."
    )

else:

    st.info("Exploring the sample e-commerce database.")


try:

    metrics = get_metrics(database)

    columns = st.columns(len(metrics))

    for column, metric in zip(columns, metrics):

        label, value = metric

        column.metric(label, value)

except Exception as error:

    st.error(f"Database error: {error}")

    st.stop()


st.divider()


question = st.text_input(
    "Ask your database",
    key="question",
    placeholder="Ask a business question..."
)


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

            with st.spinner(
                "Analyzing your question..."
            ):

                sql_query = generate_sql(
                    question,
                    database
                )

            if validate_sql(sql_query, database):

                columns, results = execute_query(
                    sql_query,
                    include_columns=True,
                    database=database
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
                    "time": elapsed_time,
                    "database": database
                }

            else:

                st.code(
                    sql_query,
                    language="sql"
                )

                st.error(
                    "Invalid or unsafe SQL query."
                )

        except Exception as error:

            st.error(
                f"Application error: {error}"
            )


response = st.session_state.response


if (
    response is not None
    and response["database"] == database
):

    st.caption(
        f"Results for: {response['question']}"
    )

    st.subheader("Generated SQL")

    st.code(
        response["sql"],
        language="sql"
    )

    st.success("SQL validation passed.")

    st.caption(
        f"Total processing time: "
        f"{response['time']:.2f} seconds"
    )

    dataframe = response["data"]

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
