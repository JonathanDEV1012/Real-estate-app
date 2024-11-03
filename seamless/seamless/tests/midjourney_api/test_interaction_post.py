from django.test import TestCase
from unittest.mock import patch, Mock
from django.conf import settings
from seamless.utils.midjourney.api import interactions_post

class TestInteractionsPost(TestCase):
    '''
    Test the interactions_post function
    '''
    @patch('seamless.utils.midjourney.api.get_application_command')
    @patch('seamless.utils.midjourney.api.post_api_call')
    def test_interactions_post_success(self, mock_post_api_call, mock_get_application_command):
        '''
        Test the interactions_post function when the API returns a 200 status code
        '''
        mock_get_application_command.return_value = (
        "1234567890",  # application_id
        {  # command
            "version": "1.0",
            "id": "1234567890",
            "name": "imagine",
            "type": 1,
        }
    )

        # Mock the return value for post_api_call
        mock_response = Mock()
        mock_response.ok = True
        mock_response.json.return_value = {"message": "success", "id": "message_id"}
        mock_post_api_call.return_value = mock_response

        # Call the function with a valid prompt
        result = interactions_post("A beautiful sunset")
        print(result)
        self.assertIsNotNone(result) 
        self.assertTrue(result.ok)  
        self.assertEqual(result.json(), {"message": "success", "id": "message_id"})  
        mock_get_application_command.assert_called_once()  # Check that the command was fetched
        self.assertEqual(mock_post_api_call.call_count, 1)  

    @patch('seamless.utils.midjourney.api.get_application_command')
    @patch('seamless.utils.midjourney.api.post_api_call')
    def test_interactions_post_failure(self, mock_post_api_call, mock_get_application_command):
        '''
        Test the interactions_post function when the API returns a 404 status code
        '''
        mock_get_application_command.return_value = (
            "1234567890",  # application_id
            {  # command
                "version": "1.0",
                "id": "1234567890",
                "name": "imagine",
                "type": 1,
            }
        )

        # Mock the return value for post_api_call to simulate failure
        mock_response = Mock()
        mock_response.ok = False
        mock_post_api_call.return_value = mock_response
        result = interactions_post("A beautiful sunset")

        self.assertIsNone(result)  # Ensure result is None on failure
        mock_get_application_command.assert_called_once()  # Check that the command was fetched
        self.assertEqual(mock_post_api_call.call_count, 1)  # Ensure post_api_call was called once
    
    @patch('seamless.utils.midjourney.api.get_application_command')
    @patch('seamless.utils.midjourney.api.post_api_call')
    def test_interactions_post_exception(self, mock_post_api_call, mock_get_application_command):
        '''
        Test the interactions_post function when an exception is raised during command fetching
        '''
        mock_get_application_command.side_effect = Exception("Error fetching command")

        # Call the function
        result = interactions_post("A beautiful sunset")

        # Assertions
        self.assertIsNone(result)
        mock_get_application_command.assert_called_once()
        mock_post_api_call.assert_not_called() 
