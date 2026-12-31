import unittest
from app import app


class RouteTests(unittest.TestCase):
    def test_home(self):
        result = app.test_client().get("/")
        self.assertEqual(result.status_code, 200)
        self.assertEqual(result.text, "DevOps CI/CD Project Running")

    def test_missing(self):
        self.assertEqual(app.test_client().get("/missing").status_code, 404)
