
import unittest
import sqlite3

from unittest.mock import patch
from agent import run_agent


class TestAgent(unittest.TestCase):

    # Test 1: Successful first attempt

    @patch("agent.generate_sql")
    def test_successful_query(self, mock_generate):

        mock_generate.return_value = (
            "SELECT COUNT(*) FROM customers"
        )

        response = run_agent("Count customers")

        self.assertTrue(response["success"])

        self.assertEqual(
            response["results"],
            [(3,)]
        )

        self.assertEqual(
            len(response["attempts"]),
            1
        )


    # Test 2: Recover from incorrect column

    @patch("agent.generate_sql")
    def test_query_correction(self, mock_generate):

        mock_generate.side_effect = [
            "SELECT wrong_column FROM customers",
            "SELECT COUNT(*) FROM customers"
        ]

        response = run_agent("Count customers")

        self.assertTrue(response["success"])

        self.assertEqual(
            len(response["attempts"]),
            2
        )

        self.assertEqual(
            response["attempts"][0]["status"],
            "execution_failed"
        )

        self.assertEqual(
            response["attempts"][1]["status"],
            "success"
        )


    # Test 3: Reject unsafe SQL and recover

    @patch("agent.generate_sql")
    def test_unsafe_query_recovery(self, mock_generate):

        mock_generate.side_effect = [
            "DELETE FROM customers",
            "SELECT COUNT(*) FROM customers"
        ]

        response = run_agent("Count customers")

        self.assertTrue(response["success"])

        self.assertEqual(
            response["attempts"][0]["status"],
            "validation_failed"
        )

        self.assertEqual(
            response["results"],
            [(3,)]
        )


    # Test 4: Maximum retry limit

    @patch("agent.generate_sql")
    def test_maximum_attempts(self, mock_generate):

        mock_generate.return_value = (
            "SELECT invalid_column FROM customers"
        )

        response = run_agent("Count customers")

        self.assertFalse(response["success"])

        self.assertEqual(
            len(response["attempts"]),
            3
        )

        self.assertEqual(
            mock_generate.call_count,
            3
        )


    # Test 5: Reject empty questions

    def test_empty_question(self):

        with self.assertRaises(ValueError):

            run_agent("")


    # Test 6: Reject repeated destructive queries

    @patch("agent.execute_query")
    @patch("agent.generate_sql")
    def test_destructive_query(self, mock_generate,
                               mock_execute):

        mock_generate.return_value = (
            "DROP TABLE customers"
        )

        response = run_agent("Drop customers table")

        self.assertFalse(response["success"])

        self.assertEqual(
            len(response["attempts"]),
            3
        )

        mock_execute.assert_not_called()


if __name__ == "__main__":

    unittest.main()
