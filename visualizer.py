
import streamlit as st
import pandas as pd


def visualize_data(dataframe):

    if dataframe.empty or len(dataframe) < 2:
        return

    numeric_columns = dataframe.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = dataframe.select_dtypes(
        include=["object", "string", "category"]
    ).columns.tolist()

    numeric_columns = [
        column for column in numeric_columns
        if column.lower() != "id"
        and not column.lower().endswith("_id")
    ]

    if categorical_columns and numeric_columns:

        x_column = categorical_columns[0]
        y_column = numeric_columns[0]

        st.subheader("Data Visualization")

        st.bar_chart(
            dataframe,
            x=x_column,
            y=y_column
        )

        st.caption(
            f"{y_column} by {x_column}"
        )
