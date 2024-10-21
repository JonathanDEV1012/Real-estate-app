from django.test import TestCase
from seamless.models import User
from rest_framework.test import APIClient
from rest_framework import status
from seamless.models import Profile
from django.urls import reverse
class LoginTest(TestCase):
    def setUp(self):
        # Create a user for testing
        self.username = '"new_user"'
        self.password = 'securepassword123'
        self.email = '"new_user@example.com"'
      
        # Create the user in the database
        self.user = User.objects.create_user(
            username=self.username,
            password=self.password,
            email=self.email
        )
        self.profile = Profile.objects.create(user=self.user)
        # Set up the test client
        self.client = APIClient()
        self.url = reverse('login')
        
    def test_login_success(self):
        # Define the login data (username and password)
        login_data = {
            'username': self.username,
            'password': self.password
        }
        # Send a POST request to the login endpoint
        response = self.client.post(self.url, login_data)
        # Check if the login was successful (status code 200 OK)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Verify the response contains the token or success message
        # self.assertIn('message', response.data)
        self.assertIn('token', response.data)
        self.assertIn('ok', response.data)
        self.assertTrue(response.data['ok'])

    def test_login_failure_invalid_password(self):
        # Incorrect password
        login_data = {
            'username': self.username,
            'password': 'wrongpassword'
        }

        # Send a POST request with the wrong password
        response = self.client.post(self.url, login_data)

        # Check for a failure response (e.g., 400 Bad Request)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
