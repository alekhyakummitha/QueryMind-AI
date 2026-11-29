
import schedule
import time
import logging

from pathlib import Path
from weather_etl import run_etl


BASE_DIR = Path(__file__).resolve().parent

LOG_FILE = BASE_DIR / "scheduler.log"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)


def refresh_weather():

    logging.info("Starting scheduled weather refresh.")

    try:

        run_etl()

        logging.info(
            "Weather ETL execution finished. "
            "Check ETL output for individual results."
        )

    except Exception:

        logging.exception(
            "Scheduled weather refresh failed."
        )


def start_scheduler():

    logging.info("QueryMind AI scheduler started.")

    logging.info("Refresh interval: 15 minutes.")

    refresh_weather()

    schedule.every(1).minutes.do(
        refresh_weather
    )

    try:

        while True:

            schedule.run_pending()

            time.sleep(1)

    except KeyboardInterrupt:

        logging.info("Scheduler stopped.")


if __name__ == "__main__":

    start_scheduler()
