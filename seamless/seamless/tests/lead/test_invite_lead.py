from django.test import TestCase
from unittest.mock import patch

from email_validator import EmailNotValidError, EmailSyntaxError
from seamless.models import Lead
from seamless.utils.emails import send_email_to_lead, email_dict
from seamless.utils.lead import invite_lead_to_onboard


class InviteLeadToOnboardTests(TestCase):

    @patch('seamless.utils.emails.send_email_to_lead')
    def test_invite_non_invited_leads(self, mock_send_email):
        lead1 = Lead.objects.create(
             email='valid1@gmail.com', 
             name='John Doe',
             industry='Finance',
             title='Data Analyst',
             country='United States',
             company='Finance Corp',
         )
         
        lead2 = Lead.objects.create(
             email='valid2@gmail.com', 
             name='Smith Doe',
             industry='Finance',
             title='Data Analyst',
             country='United States',
             company='Finance Corp',
         )
        
        mock_send_email.return_value = True
        
        invite_lead_to_onboard([lead1, lead2])

        lead1.refresh_from_db()
        lead2.refresh_from_db()

        print(f"Lead 1 invited status: {lead1.invited}")  # Debug line
        print(f"Lead 2 invited status: {lead2.invited}")  # Debug line

        self.assertTrue(lead1.invited)
        self.assertTrue(lead2.invited)
    
    