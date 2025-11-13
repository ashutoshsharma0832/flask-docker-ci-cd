# test_app.py
import unittest
from app import app

class TestApp(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()

    def test_home(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Hello, CI/CD!", response.data)

    def test_greet(self):
        response = self.app.get('/greet/Ashutosh')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Ashutosh", response.data)

if __name__ == "__main__":
    unittest.main()



#Test