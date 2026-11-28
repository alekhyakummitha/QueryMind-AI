
import sqlite3
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_FOLDER = BASE_DIR / "data"
DATABASE_NAME = BASE_DIR / "olist.db"


DATASETS = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}


def load_datasets():

    missing_files = [
        filename
        for filename in DATASETS.values()
        if not (DATA_FOLDER / filename).exists()
    ]

    if missing_files:
        print("Missing files:", missing_files)
        return

    connection = sqlite3.connect(DATABASE_NAME)

    total_records = 0

    try:

        for table_name, file_name in DATASETS.items():

            file_path = DATA_FOLDER / file_name

            print(f"\nProcessing {table_name}...")

            dataframe = pd.read_csv(file_path)

            original_count = len(dataframe)

            dataframe.columns = (
                dataframe.columns
                .str.strip()
                .str.lower()
            )

            dataframe = dataframe.drop_duplicates()

            cleaned_count = len(dataframe)

            dataframe.to_sql(
                table_name,
                connection,
                if_exists="replace",
                index=False,
                chunksize=5000
            )

            total_records += cleaned_count

            print(f"Original records: {original_count}")

            print(
                f"Duplicates removed: "
                f"{original_count - cleaned_count}"
            )

            print(f"Records loaded: {cleaned_count}")

        print("\nETL pipeline completed successfully!")

        print(f"Total records loaded: {total_records}")

    finally:

        connection.close()


if __name__ == "__main__":

    load_datasets()
