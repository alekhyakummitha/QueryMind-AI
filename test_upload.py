
import unittest
import sqlite3
import pandas as pd

from upload_database import (
    create_upload_database,
    delete_upload_database
)


class TestUploadDatabase(unittest.TestCase):

    def test_database_creation(self):

        dataframe = pd.DataFrame({
            "product": ["Laptop", "Phone", "Monitor"],
            "price": [900, 500, 250]
        })

        database_path = create_upload_database(
            dataframe
        )

        try:

            self.assertTrue(database_path.exists())

            connection = sqlite3.connect(database_path)

            try:

                result = connection.execute(
                    "SELECT SUM(price) FROM uploaded_data"
                ).fetchone()[0]

                self.assertEqual(result, 1650)

            finally:

                connection.close()

        finally:

            delete_upload_database(database_path)

        self.assertFalse(database_path.exists())

    def test_database_isolation(self):

        dataframe = pd.DataFrame({
            "sales": [100, 200]
        })

        first = create_upload_database(dataframe)

        try:

            second = create_upload_database(dataframe)

            try:

                self.assertNotEqual(first, second)

            finally:

                delete_upload_database(second)

        finally:

            delete_upload_database(first)


if __name__ == "__main__":

    unittest.main()
