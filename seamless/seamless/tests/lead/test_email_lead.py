from django.test import TestCase
from unittest.mock import patch
from seamless.utils.emails import send_email_to_lead
from email_validator import EmailSyntaxError, EmailNotValidError

class SendEmailToLeadTests(TestCase):
    
    @patch('seamless.utils.emails.validate_email')
    @patch('seamless.utils.emails.email_dict', new_callable=dict)
    @patch('builtins.print')  # Mock the print function
    def test_invalid_email_syntax(self, mock_print, mock_email_dict, mock_validate):
        lead = type('Lead', (object,), {'email': 'invalid-email'})()  # Mocking a Lead object
        mock_email_dict['onboarding'] = 'Mock Template'
        mock_validate.side_effect = EmailSyntaxError('Invalid syntax')         # Simulate EmailSyntaxError for invalid syntax
        
        result = send_email_to_lead(lead, 'onboarding')

        self.assertFalse(result)  # Should return False
        mock_print.assert_called_once_with('emailinvalid-emailis not syntacitically correct email')
