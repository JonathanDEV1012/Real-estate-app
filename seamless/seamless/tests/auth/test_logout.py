from rest_framework.test import APIClient, APITestCase
from rest_framework.authtoken.models import Token
from django.contrib.auth import get_user_model
from rest_framework import status
from django.urls import reverse

User = get_user_model()

class LogoutViewTestCase(APITestCase):
    '''
    Test cases for the logout view
    '''
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.token = Token.objects.create(user=self.user)
        self.url = reverse('logout')
        
    def test_successful_logout(self):
        '''
        Test the successful logout of a user
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {"message": "Successfully logged out."})
        self.assertFalse(Token.objects.filter(user=self.user).exists())     # Check if the token is deleted

    def test_logout_with_valid_token(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)     # Log out with a valid token
        response = self.client.post(self.url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {"message": "Successfully logged out."})
        self.assertFalse(Token.objects.filter(user=self.user).exists())


    def test_logout_with_already_deleted_token(self):
        '''
        Test the logout of a user with an already deleted token
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        response = self.client.post(self.url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)  # Ensure successful logout
        self.assertFalse(Token.objects.filter(user=self.user).exists())

        response = self.client.post(self.url)
        
        # Check response status and error message
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(
            response.data, 
            {"detail": "Invalid token."}  # Match the default error response format of DRF
        )
    