"""
Unit tests for the Flask API endpoints.
"""
import unittest
import json
from app import create_app

class TestFlaskAPI(unittest.TestCase):
    """Test suite for the API endpoints."""

    def setUp(self):
        """Set up the test client and initialize the app in testing mode."""
        self.app = create_app('testing')
        self.client = self.app.test_client()

    def test_home_endpoint(self):
        """Test the GET / endpoint."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode('utf-8'), "Welcome to Flask API!")

    def test_student_endpoint(self):
        """Test the GET /student endpoint."""
        response = self.client.get('/student')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['name'], 'Shrey')
        self.assertEqual(data['course'], 'Python Internship')
        self.assertEqual(data['status'], 'Active')

    def test_add_endpoint_success(self):
        """Test the POST /add endpoint with valid JSON data."""
        payload = {"hobby": "Coding", "skills": ["Python", "Flask"]}
        response = self.client.post(
            '/add',
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['message'], 'Data received')
        self.assertEqual(data['your_data'], payload)

    def test_add_endpoint_invalid(self):
        """Test the POST /add endpoint with invalid/missing JSON data."""
        response = self.client.post(
            '/add',
            data="Not JSON",
            content_type='text/plain'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertEqual(data['error'], 'Bad Request')

if __name__ == '__main__':
    unittest.main()
