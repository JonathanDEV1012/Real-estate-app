from django.test import TestCase
from django.urls import reverse
from unittest.mock import patch
from config.serializers import PasswordResetSerializer
from seamless.models import User
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator
from django.conf import settings

class PasswordResetSerializerTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser",email='user@gmail.com', password='testpass')
    
    
    def test_valid_email(self):
        serializer = PasswordResetSerializer(data={'email': 'user@gmail.com'})
        self.assertTrue(serializer.is_valid())
        validated_email = serializer.validate_email('user@gmail.com')
        self.assertEqual(validated_email, 'user@gmail.com')
        
    def test_invalid_email(self):
        serializer = PasswordResetSerializer(data={'email': 'invalid@example.com'})
        self.assertFalse(serializer.is_valid())
        self.assertIn('email', serializer.errors)
        

   
    # @patch('config.mail.mailchimp_transactional_view')
    def test_save_creates_reset_link_and_sends_email(self):
        serializer = PasswordResetSerializer(data={'email': 'user@gmail.com'})
        self.assertTrue(serializer.is_valid())  # Ensure the data is valid
        serializer.save()

        token = default_token_generator.make_token(self.user)
        uid = urlsafe_base64_encode(force_bytes(self.user.pk))
        expected_reset_url = f"{settings.FRONT_END_URL}{reverse('password_change', kwargs={'uidb64': uid, 'token': token})}"
       
        



