
import unittest
import sqlite3

from validator import validate_sql
from query import execute_query


class TestMultiDatabase(unittest.TestCase):

    def test_sample_table(self):

        self.assertTrue(
            validate_sql(
                "SELECT * FROM customers",
                "sample"
            )
        )

    def test_olist_table(self):

        self.assertTrue(
            validate_sql(
                "SELECT * FROM payments",
                "olist"
            )
        )

    def test_wrong_database(self):

        self.assertFalse(
            validate_sql(
                "SELECT * FROM payments",
                "sample"
            )
        )

    def test_olist_delete(self):

        self.assertFalse(
            validate_sql(
                "DELETE FROM orders",
                "olist"
            )
        )

    def test_olist_read(self):

        results = execute_query(
            "SELECT COUNT(*) FROM orders",
            database="olist"
        )

        self.assertGreater(results[0][0], 0)

    def test_olist_write_blocked(self):

        with self.assertRaises(sqlite3.Error):

            execute_query(
                "DELETE FROM orders",
                database="olist"
            )

    def test_unknown_database(self):

        with self.assertRaises(ValueError):

            execute_query(
                "SELECT * FROM customers",
                database="unknown"
            )

    def test_metadata_blocked(self):

        with self.assertRaises(sqlite3.Error):

            execute_query(
                "SELECT * FROM sqlite_master",
                database="olist"
            )


if __name__ == "__main__":

    unittest.main()
