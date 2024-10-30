from django.test import TestCase
from config.mail.mail_content import get_email_content, get_email_template_content
from seamless.models import User

class GetEmailContentTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='testuser@example.com',
            password='password123'
        )
    
    def test_password_reset_template(self):
        """
        Test that the correct email content is returned for 'password_reset' template.
        """
        template = 'password_reset'
        user_email = 'testuser@example.com'
        expected_content = {
            'from_email': 'hello@seamless-studio.com',
            'from_name': 'Seamless Support',
            'subject': 'Reset your password',
            'to': [
                {
                    'email': 'testuser@example.com',
                    'type': 'to'
                },
            ]
        }
        
        result = get_email_content(template, user_email)
        self.assertEqual(result, expected_content)

    def test_account_update_template(self):
        """
        Test that the correct email content is returned for any non-'password_reset' template.
        """
        template = 'account_update'
        user_email = 'testuser@example.com'
        expected_content = {
            'from_email': 'hello@seamless-studio.com',
            'from_name': 'Seamless Support',
            'subject': 'Account details successfully updated',
            'to': [
                {
                    'email': 'testuser@example.com',
                    'type': 'to'
                },
            ]
        }
        result = get_email_content(template, user_email)
        self.assertEqual(result, expected_content)    

    def test_password_reset_template_for_email_content(self):
        """
        Test that the function returns correct content for the 'password_reset' template.
        """
        template = 'password_reset'
        url = '' 
        
        expected_result = [
            {
                'full_name': 'testuser'
            },
            {
                'url': ''
            }
        ]
        
        result = get_email_template_content(template, self.user, url)
        self.assertEqual(result, expected_result)

    def test_non_password_reset_template(self):
        """
        Test that the function returns correct content for a non-'password_reset' template.
        """
        template = ''
        
        expected_result = [
            {
                'full_name': 'testuser'
            }
        ]
        result = get_email_template_content(template, self.user, '')      
        self.assertEqual(result, expected_result)
