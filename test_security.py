
import unittest
import sqlite3

from validator import validate_sql
from query import execute_query


class TestSQLSecurity(unittest.TestCase):

    def test_valid_select(self):

        self.assertTrue(
            validate_sql(
                "SELECT * FROM customers"
            )
        )

    def test_valid_aggregation(self):

        self.assertTrue(
            validate_sql(
                "SELECT SUM(price) FROM products"
            )
        )

    def test_delete(self):

        self.assertFalse(
            validate_sql("DELETE FROM customers")
        )

    def test_drop(self):

        self.assertFalse(
            validate_sql("DROP TABLE products")
        )

    def test_update(self):

        self.assertFalse(
            validate_sql(
                "UPDATE products SET price = 0"
            )
        )

    def test_unauthorized_table(self):

        self.assertFalse(
            validate_sql("SELECT * FROM employees")
        )

    def test_multiple_statements(self):

        self.assertFalse(
            validate_sql(
                "SELECT * FROM customers; "
                "DROP TABLE customers;"
            )
        )

    def test_empty_query(self):

        self.assertFalse(
            validate_sql("")
        )

    def test_invalid_syntax(self):

        self.assertFalse(
            validate_sql("SELEC FROM products")
        )

    def test_database_read(self):

        results = execute_query(
            "SELECT COUNT(*) FROM customers"
        )

        self.assertEqual(results[0][0], 3)

    def test_database_write_blocked(self):

        with self.assertRaises(sqlite3.Error):

            execute_query(
                "DELETE FROM customers"
            )

    def test_metadata_access_blocked(self):

        with self.assertRaises(sqlite3.Error):

            execute_query(
                "SELECT * FROM sqlite_master"
            )

    def test_unauthorized_function(self):

        with self.assertRaises(sqlite3.Error):

            execute_query(
                "SELECT randomblob(100)"
            )


if __name__ == "__main__":
    unittest.main()
