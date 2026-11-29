
import unittest

from unittest.mock import patch
from fastapi.testclient import TestClient
from api import app


client = TestClient(app)


class TestAPI(unittest.TestCase):

    def test_home(self):

        response = client.get("/")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json()["application"],
            "QueryMind AI"
        )


    def test_health(self):

        response = client.get("/health")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json()["status"],
            "healthy"
        )


    def test_list_databases(self):

        response = client.get("/databases")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            "sample",
            response.json()["databases"]
        )


    def test_schema(self):

        response = client.get("/schema/sample")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            "customers",
            response.json()["schema"]
        )


    def test_database_summary(self):

        response = client.get("/summary/sample")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json()["total_tables"],
            3
        )


    def test_valid_sql(self):

        response = client.post(
            "/query",
            json={
                "sql": "SELECT COUNT(*) FROM customers",
                "database": "sample"
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json()["results"],
            [[3]]
        )


    def test_unsafe_sql(self):

        response = client.post(
            "/query",
            json={
                "sql": "DELETE FROM customers",
                "database": "sample"
            }
        )

        self.assertEqual(response.status_code, 400)


    def test_invalid_database(self):

        response = client.get("/schema/unknown")

        self.assertEqual(response.status_code, 422)


    def test_empty_question(self):

        response = client.post(
            "/ask",
            json={
                "question": "",
                "database": "sample"
            }
        )

        self.assertEqual(response.status_code, 422)


    def test_knowledge_search(self):

        response = client.post(
            "/knowledge/search",
            json={
                "question": "Merchandise revenue",
                "database": "olist"
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertTrue(
            len(response.json()["documents"]) > 0
        )


    @patch("api.run_smart_agent")
    def test_ai_agent(self, mock_agent):

        mock_agent.return_value = {
            "selected_tool": "sql_query",
            "database": "sample",
            "result": {
                "success": True,
                "columns": ["customer_count"],
                "results": [[3]]
            }
        }

        response = client.post(
            "/ask",
            json={
                "question": "How many customers?",
                "database": "sample"
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json()["selected_tool"],
            "sql_query"
        )

        mock_agent.assert_called_once_with(
            "How many customers?",
            "sample"
        )


if __name__ == "__main__":

    unittest.main()
