
import unittest

from backend.legal_knowledge import search_legal_topics


class TestLegalKnowledge(unittest.TestCase):

    def test_workplace_rights(self):
        results = search_legal_topics("What are women's workplace rights?")
        titles = [topic["title"] for topic in results]
        self.assertIn("Workplace Sexual Harassment", titles)

    def test_domestic_violence(self):
        results = search_legal_topics("What protection is available against domestic violence?")
        titles = [topic["title"] for topic in results]
        self.assertIn("Domestic Violence", titles)

    def test_marriage_rights(self):
        results = search_legal_topics("What are women's marriage rights?")
        titles = [topic["title"] for topic in results]
        self.assertIn("Marriage Rights", titles)

    def test_property_rights(self):
        results = search_legal_topics("What are women's property and inheritance rights?")
        titles = [topic["title"] for topic in results]
        self.assertIn("Property and Inheritance Rights", titles)

    def test_dowry_harassment(self):
        results = search_legal_topics("What is dowry harassment?")
        titles = [topic["title"] for topic in results]
        self.assertIn("Dowry Harassment", titles)

    def test_free_legal_aid(self):
        results = search_legal_topics("How can women get free legal aid?")
        titles = [topic["title"] for topic in results]
        self.assertIn("Free Legal Aid", titles)

    def test_unrelated_question(self):
        results = search_legal_topics("What is the weather tomorrow?")
        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main()
