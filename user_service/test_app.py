import unittest
from app import app

class UserServiceTest(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()

    def test_register_user(self):
        response = self.app.post('/register', json={"name": "Alice"})
        self.assertEqual(response.status_code, 201)
        self.assertIn(b"User registered successfully", response.data)

    def test_get_users(self):
        self.app.post('/register', json={"name": "Bob"})
        response = self.app.get('/users')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Bob", response.data)

if __name__ == "__main__":
    unittest.main()