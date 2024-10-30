from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse # Adjust according to your actual model
from config.serializers import SignUpSerializer
from seamless.models import User

class SignUpViewTests(APITestCase):
    def setUp(self):
        # You can set up any common test data here if necessary
        self.url = reverse('signup')  # Adjust the URL name according to your urls.py

    def test_signup_success(self):
        """Test successful sign-up."""
        data = {
            'username': 'testuser',
            'email': 'testuser@example.com',
            'password': 'testpassword123',
            'is_staff': False,
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


    def test_signup_username_already_taken(self):
        """Test sign-up with a username that's already taken."""
        User.objects.create_user(username='testuser', email='testuser1@example.com', password='testpassword123')
        data = {
            'username': 'testuser',
            'email': 'testuser2@example.com',
            'password': 'testpassword123'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('username', response.data)

    def test_signup_invalid_email(self):
        """Test sign-up with an invalid email format."""
        data = {
            'username': 'testuser2',
            'email': 'invalid-email',
            'password': 'testpassword123'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)
