import unittest
from app import app

class BookServiceTest(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()

    def test_get_books(self):
        response = self.app.get('/books')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"DevOps Handbook", response.data)

if __name__ == "__main__":
    unittest.main()