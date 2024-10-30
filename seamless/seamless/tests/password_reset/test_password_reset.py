from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from unittest.mock import patch
from django.urls import reverse
from seamless.models import User

class PasswordResetViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='testuser@example.com',
            password='testpassword123'
        )
        self.client = APIClient()
        self.url =  reverse('password_reset')

    def test_password_reset_success(self):
        """Test successful password reset request."""
        data = {
            'email': 'testuser@example.com'
        }
        response = self.client.post(self.url, data)

        # Assertions
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {"message": "Password reset link sent to email."})

    def test_password_reset_invalid_email(self):
        """
        Test a password reset request with an invalid email.
        """
        data = {'email': 'nonexistent@example.com'}
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)  

    def test_password_reset_missing_email(self):
        """
        Test a password reset request without an email.
        """
        data = {}
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)  # Check for required field erro
  