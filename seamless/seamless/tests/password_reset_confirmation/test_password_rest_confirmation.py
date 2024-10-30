from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode
from seamless.models import User  # Adjust import as per your app structure
from django.utils.encoding import force_bytes
from rest_framework.authtoken.models import Token

class PasswordResetConfirmViewTests(APITestCase):

    def setUp(self):
        
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='oldpassword123'
        )
        self.token = Token.objects.create(user=self.user)
        self.uidb64 = urlsafe_base64_encode(force_bytes(self.user.pk))  # Encode user's ID to generate uidb64
        self.client = APIClient()
        self.url = reverse('password_change', kwargs={'uidb64': self.uidb64, 'token': self.token.key})

    def test_password_reset_successful(self):
        '''
        Test successful password reset with valid UID and token
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        data = {
            'new_password': 'NewPassword123'
        }
        response = self.client.post(self.url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['message'], "Password has been reset successfully.")
        self.user.refresh_from_db()  # Refresh user instance to get updated password
        self.assertTrue(self.user.check_password('NewPassword123'))

    def test_password_reset_with_invalid_token(self):
        '''
        Test password reset with an invalid token.
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        invalid_token_url = reverse('password_change', kwargs={'uidb64': self.uidb64, 'token': 'invalidtoken123'})
        data = {
            'new_password': 'NewPassword123'
        }
        response = self.client.post(invalid_token_url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('Invalid token or expired token', str(response.data['non_field_errors']))

   