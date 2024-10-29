# from django.test import TestCase, RequestFactory
# from unittest.mock import patch 
# from django.http import JsonResponse 
# from config.views import send_view
# from django.urls import reverse

# class SendViewTests(TestCase):
#     def setUp(self):
#         self.factory = RequestFactory()
#         self.url = reverse('mailchimp-send')  # Adjust to your actual URL path

#     @patch('config.mail.transactional_view.mailchimp_transactional_view')
#     def test_send_view_success(self, mock_mailchimp_view):
#         """Test successful call to mailchimp_transactional_view."""
#         # Set up a mock return value
#         mock_mailchimp_view.return_value = JsonResponse({'status': 'success'})

#         # Create a mock request
#         request = self.factory.post(self.url, {'email': 'testuser@example.com', 'template': 'welcome'})
        
#         # Call the view
#         response = send_view(request)

#         # Assertions
#         self.assertEqual(response.status_code, 200)
#         self.assertEqual(response.json(), {'detail': 'Email has been sent', 'response': {}})
#         mock_mailchimp_view.assert_called_once_with('welcome_email', user ={'email':'testuser@example.com'}, url = 'http://testserver/mailchimp-send/')

    # @patch('config.mail.transactional_view.mailchimp_transactional_view')
    # def test_send_view_no_email(self, mock_mailchimp_view):
    #     """Test send_view when no email is provided in the request."""
    #     mock_mailchimp_view.return_value = JsonResponse({'status': 'error', 'message': 'Email is required.'})

    #     # Create a mock request without 'email'
    #     request = self.factory.post(self.url, {'template': 'welcome'})
        
    #     # Call the view
    #     response = send_view(request)

    #     # Assertions
    #     self.assertEqual(response.status_code, 400)
    #     self.assertEqual(response.json(), {'status': 'error', 'message': 'Email is required.'})
    #     mock_mailchimp_view.assert_not_called()  # Ensure the mailchimp function was not called

    # @patch('config.mail.transactional_view.mailchimp_transactional_view')
    # def test_send_view_no_template(self, mock_mailchimp_view):
    #     """Test send_view when no template is provided in the request."""
    #     mock_mailchimp_view.return_value = JsonResponse({'status': 'error', 'message': 'Template is required.'})

    #     # Create a mock request without 'template'
    #     request = self.factory.post(self.url, {'email': 'testuser@example.com'})
        
    #     # Call the view
    #     response = send_view(request)

    #     # Assertions
    #     self.assertEqual(response.status_code, 400)
    #     self.assertEqual(response.json(), {'status': 'error', 'message': 'Template is required.'})
    #     mock_mailchimp_view.assert_not_called()  # Ensure the mailchimp function was not called

