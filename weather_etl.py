
import sqlite3
import requests

from pathlib import Path
from datetime import datetime, timezone
from api_client import fetch_weather


BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = BASE_DIR / "weather.db"


CITIES = [
    ("Jersey City", 40.7178, -74.0431),
    ("New York", 40.7128, -74.0060),
    ("Dallas", 32.7767, -96.7970),
    ("Chicago", 41.8781, -87.6298),
    ("San Francisco", 37.7749, -122.4194)
]


def initialize_database():

    with sqlite3.connect(DATABASE_PATH) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS weather (
                weather_id INTEGER PRIMARY KEY,
                city TEXT NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                observation_time TEXT NOT NULL,
                temperature_c REAL,
                humidity_percent REAL,
                wind_speed_kmh REAL,
                precipitation_mm REAL,
                fetched_at TEXT NOT NULL,

                UNIQUE(city, observation_time)
            )
        """)

        connection.commit()


def transform_weather(city, latitude, longitude, data):

    current = data["current"]

    return (
        city,
        latitude,
        longitude,
        current["time"],
        current["temperature_2m"],
        current["relative_humidity_2m"],
        current["wind_speed_10m"],
        current["precipitation"],
        datetime.now(timezone.utc).isoformat()
    )


def load_weather(record):

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.execute("""
            INSERT OR IGNORE INTO weather (
                city,
                latitude,
                longitude,
                observation_time,
                temperature_c,
                humidity_percent,
                wind_speed_kmh,
                precipitation_mm,
                fetched_at
            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

        """, record)

        connection.commit()

        return cursor.rowcount


def run_etl():

    initialize_database()

    inserted = 0
    skipped = 0
    failed = 0

    for city, latitude, longitude in CITIES:

        try:

            print(f"Fetching weather for {city}...")

            data = fetch_weather(
                latitude,
                longitude
            )

            record = transform_weather(
                city,
                latitude,
                longitude,
                data
            )

            rows = load_weather(record)

            if rows == 1:

                inserted += 1

                print("New record inserted.")

            else:

                skipped += 1

                print("Duplicate record skipped.")

        except (
            requests.RequestException,
            KeyError,
            ValueError,
            TypeError,
            sqlite3.Error
        ) as error:

            failed += 1

            print(f"Failed for {city}: {error}")

    print("\nETL execution completed.")

    print(f"New records: {inserted}")
    print(f"Duplicates skipped: {skipped}")
    print(f"Failed requests or records: {failed}")


if __name__ == "__main__":

    run_etl()
