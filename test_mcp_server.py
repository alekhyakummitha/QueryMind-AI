
import unittest

from mcp_server import (
    list_databases,
    inspect_schema,
    summarize_database,
    run_read_only_query,
    search_business_knowledge
)


class TestMCPServer(unittest.TestCase):

    def test_list_databases(self):

        databases = list_databases()

        self.assertIn("sample", databases)
        self.assertIn("olist", databases)
        self.assertIn("weather", databases)


    def test_schema(self):

        schema = inspect_schema("sample")

        self.assertIn("customers", schema)
        self.assertIn("products", schema)


    def test_database_summary(self):

        result = summarize_database("sample")

        self.assertTrue(result["success"])

        self.assertEqual(
            result["total_tables"],
            3
        )


    def test_valid_query(self):

        result = run_read_only_query(
            "SELECT COUNT(*) FROM customers",
            "sample"
        )

        self.assertTrue(result["success"])

        self.assertEqual(
            result["results"],
            [[3]]
        )


    def test_unsafe_query(self):

        result = run_read_only_query(
            "DELETE FROM customers",
            "sample"
        )

        self.assertFalse(result["success"])


    def test_knowledge_search(self):

        results = search_business_knowledge(
            "Merchandise revenue",
            "olist"
        )

        self.assertTrue(len(results) > 0)

        self.assertEqual(
            results[0]["topic"],
            "Revenue and sales"
        )


    def test_unsupported_database(self):

        with self.assertRaises(ValueError):

            inspect_schema("unknown")


if __name__ == "__main__":

    unittest.main()
