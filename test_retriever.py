
import unittest

from retriever import (
    retrieve_knowledge,
    build_retrieved_context
)


class TestRetriever(unittest.TestCase):

    def test_revenue_retrieval(self):

        results = retrieve_knowledge(
            "Merchandise revenue and sales",
            "olist"
        )

        self.assertTrue(len(results) > 0)

        self.assertEqual(
            results[0]["topic"],
            "Revenue and sales"
        )


    def test_database_filtering(self):

        results = retrieve_knowledge(
            "Revenue",
            "sample"
        )

        for result in results:

            self.assertNotIn(
                "Brazilian reais",
                result["content"]
            )


    def test_empty_question(self):

        self.assertEqual(
            retrieve_knowledge("", "sample"),
            []
        )


    def test_unknown_database(self):

        self.assertEqual(
            retrieve_knowledge("Revenue", "unknown"),
            []
        )


    def test_top_k_limit(self):

        results = retrieve_knowledge(
            "Customer revenue payment orders",
            "olist",
            top_k=2
        )

        self.assertLessEqual(
            len(results),
            2
        )


    def test_context_generation(self):

        context = build_retrieved_context(
            "Merchandise revenue",
            "olist"
        )

        self.assertIn(
            "SUM(order_items.price)",
            context
        )


if __name__ == "__main__":

    unittest.main()
