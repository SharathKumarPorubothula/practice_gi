
import unittest
from app import app


class TestFlaskApp(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_api(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json["message"],
            "Welcome to GitHub Actions Demo"
        )

    def test_add_numbers(self):
        response = self.client.get("/add/10/20")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["result"], 30)

    def test_add_negative_numbers(self):
        response = self.client.get("/add/-10/20")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["result"], 30)


if __name__ == "__main__":
    unittest.main()
