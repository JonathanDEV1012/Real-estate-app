from django.test import TestCase
from rest_framework.exceptions import ValidationError
from seamless.models import User, Profile
from config.serializers import SignUpSerializer

class SignUpSerializerTestCase(TestCase):

    def test_successful_user_creation(self):
        '''
        Test if a user can be created successfully with valid data.
        '''
        data = {
            'username': 'testuser',
            'email': 'test@gmail.com',
            'password': 'SecureP@ssword123',
            'is_staff': False
        }
        serializer = SignUpSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        profile = serializer.save()
        self.assertIsInstance(profile, Profile)
        self.assertEqual(profile.user.username, data['username'])

    def test_missing_required_fields(self):
        '''
        Test if a user cannot be created without required fields.
        '''
        data = {'username': 'testuser'}
        serializer = SignUpSerializer(data=data)
        with self.assertRaises(ValidationError):
            serializer.is_valid(raise_exception=True)

    