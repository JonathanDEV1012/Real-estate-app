from django.test import TestCase
from email_validator import EmailNotValidError, EmailSyntaxError
from seamless.models import Lead  # Replace with actual path to Lead model
from seamless.utils import send_email_to_lead  # Replace with actual path to function

class SendEmailToLeadExceptionTests(TestCase):

    def setUp(self):
        # Set up a sample lead with different types of emails
        self.lead_valid = Lead(email="valid.email@gmail.com")
        self.lead_invalid_syntax = Lead(email="invalid-email")
        self.invalid_email = Lead(email="testt1@t2example123e-13.xyz")

    def test_send_email_with_valid_email_and_template(self):
        result = send_email_to_lead(self.lead_valid, 'onboarding')
        self.assertTrue(result)  # Expecting True if everything is correct

    def test_send_email_with_syntax_error(self):
        # Directly simulate behavior for invalid syntax email
        result = send_email_to_lead(self.lead_invalid_syntax, 'welcome')
        self.assertFalse(result)  # Expecting False due to syntax error

    def test_send_email_with_not_valid_email(self):
        # Test with an email type that does not exist in the template
        result = send_email_to_lead(self.invalid_email, 'onboarding')
        self.assertFalse(result)  # Expecting False due to no template

    def test_send_email_with_invalid_template(self):
        # Test with a template that does not exist
        result = send_email_to_lead(self.invalid_email, 'plan_signup')
        self.assertFalse(result)  # Expecting False due to no template
