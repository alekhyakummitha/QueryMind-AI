
import pandas as pd
import re
from io import BytesIO


MAX_FILE_SIZE = 10 * 1024 * 1024
MAX_ROWS = 100000
MAX_COLUMNS = 100


def clean_column_names(columns):

    cleaned = []
    used = set()

    for column in columns:

        name = str(column).strip().lower()

        name = re.sub(r"[^a-z0-9_]", "_", name)

        if not name or name[0].isdigit():
            name = "column_" + name

        base = name
        counter = 1

        while name in used:
            name = f"{base}_{counter}"
            counter += 1

        used.add(name)
        cleaned.append(name)

    return cleaned


def process_uploaded_file(uploaded_file):

    if uploaded_file.size > MAX_FILE_SIZE:
        raise ValueError("File exceeds the 10 MB limit.")

    filename = uploaded_file.name.lower()

    file_data = BytesIO(uploaded_file.getvalue())

    if filename.endswith(".csv"):

        dataframe = pd.read_csv(
            file_data,
            nrows=MAX_ROWS + 1
        )

    elif filename.endswith(".xlsx"):

        dataframe = pd.read_excel(
            file_data,
            engine="openpyxl",
            nrows=MAX_ROWS + 1
        )

    else:

        raise ValueError(
            "Only CSV and XLSX files are supported."
        )

    if dataframe.empty:
        raise ValueError("The uploaded dataset is empty.")

    if len(dataframe) > MAX_ROWS:
        raise ValueError("Dataset exceeds 100,000 rows.")

    if len(dataframe.columns) > MAX_COLUMNS:
        raise ValueError("Dataset exceeds 100 columns.")

    dataframe.columns = clean_column_names(
        dataframe.columns
    )

    return dataframe
