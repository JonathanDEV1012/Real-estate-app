from django.test import TestCase
from seamless.models import User
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient, APITestCase
from config.serializers import PasswordResetConfirmSerializer
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from rest_framework import serializers

class PasswordResetConfirmSerializerTest(APITestCase):
    '''
    Test the PasswordResetConfirmSerializer
    '''
    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='oldpassword123'
        )
        self.token = Token.objects.create(user=self.user)
        self.uidb64 = urlsafe_base64_encode(force_bytes(self.user.pk)) 
        self.client = APIClient()

    def test_valid_password_reset(self):
        '''
        Test the serializer with valid data
        '''
        self.client.credentials(HTTP_AUTHORIZATION='token'+ self.token.key)
        data = {
            'uidb64': self.uidb64,
            'token': self.token.key,
            'new_password': 'NewPassword123'
        }
        serializer = PasswordResetConfirmSerializer(data=data)
        is_valid = serializer.is_valid()

        if not is_valid:
            print(serializer.errors)
        self.assertTrue(is_valid)    
        serializer.save()

        # # Verify the password has been changed
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('NewPassword123'))

    def test_invalid_uid(self):
        '''
        Test the serializer with invalid uidb64
        '''
        data = {
            'uidb64': 'invalid_uid',
            'token': self.token.key,
            'new_password': 'NewPassword123'
        }
        serializer = PasswordResetConfirmSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('Invalid user', serializer.errors['non_field_errors'])

    def test_invalid_token(self):
        '''
        Test the serializer with invalid token
        '''
        another_user = User.objects.create_user(
            username='anotheruser',
            email='another@example.com',
            password='anotherpassword123'
        )
        wrong_token = Token.objects.create(user=another_user)  # Token from a different user

        data = {
            'uidb64': self.uidb64,
            'token': wrong_token.key,
            'new_password': 'NewPassword123'
        }
        serializer = PasswordResetConfirmSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('Invalid token or expired token', serializer.errors['non_field_errors'])

   