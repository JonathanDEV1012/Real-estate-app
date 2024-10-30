import json
from django.test import TestCase
from django.http import JsonResponse
from unittest.mock import patch
from config.mail.transactional_view import mailchimp_transactional_view  # Replace with your actual path
from config.mail.transactional_view import get_email_template

class MailchimpTransactionalViewTests(TestCase):

    def setUp(self):
        """
        Set up a test user for the tests.
        """
        self.user = type('User', (object,), {
            'email': 'test@example.com',
            'username': 'testuser',  
            'password': 'testpassword'  
        })()
        self.template = 'some_template'
        self.url = 'https://example.com/reset-password'

    
    @patch('config.mail.transactional_view.get_email_template') 
    @patch('config.mail.mail_content.get_email_content')
    @patch('config.mail.mail_content.get_email_template_content')
    @patch('config.mail.client.mailchimp_client.messages.send_template')
    def test_mailchimp_transactional_view_success(self, mock_send_template, mock_get_email_template_content, mock_get_email_content, mock_get_email_template):
        """Test successful sending of an email through Mailchimp."""

        # Mock the response from the Mailchimp client
        mock_send_template.return_value = {
                'id': 'mock_email_id',
                'status': 'sent'
            }

        # Mock the necessary email functions
        mock_get_email_template.return_value = 'mock_template_name'
        mock_get_email_content.return_value = 'mock_mail_content'
        mock_get_email_template_content.return_value = [{'name': 'var_name', 'content': 'var_content'}]

        # Call the view with the mocked client and other dependencies
        response = mailchimp_transactional_view(self.template, self.user, self.url)

        # Assert the response is a JsonResponse
        self.assertIsInstance(response, JsonResponse)

        # Assert the response status code is 200
        self.assertEqual(response.status_code, 200)

        # Create the expected response
        expected_response = {
            'detail': 'Email has been sent',
            'response': {
                'id': 'mock_email_id',
                'status': 'sent'
            },
        }
        
        # Compare the actual response with the expected response
        self.assertEqual(response.content, JsonResponse(expected_response).content)

    
    def test_template_password_reset(self):
        """
        Test that the correct message is returned for 'password_reset' template.
        """
        template = 'password_reset'
        expected_result = 'Reset Your Password'
        result = get_email_template(template)
        self.assertEqual(result, expected_result)
    
    def test_template_account_update(self):
        """
        Test that the correct message is returned for a template other than 'password_reset'.
        """
        template = 'account_update'
        expected_result = 'Your Seamless Studio Account Details Have Been Updated'
        result = get_email_template(template)
        self.assertEqual(result, expected_result)
        