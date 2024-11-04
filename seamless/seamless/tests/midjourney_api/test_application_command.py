from django.test import TestCase
from unittest.mock import patch, Mock
from django.conf import settings
from seamless.utils.midjourney.api import get_application_command

class TestApplicationCommand(TestCase):
    '''
    Test the get_application_command function
    '''
    @patch('seamless.utils.midjourney.api.get_api_call')
    def test_get_application_command_success(self, mock_get_api_call):
        '''
        Test the get_application_command function when the API returns a 200 status code
        '''
        mock_response = Mock()
        mock_response.ok = True
        mock_response.json.return_value = {
            "application_commands": [
                {
                    "application_id": "1234567890",
                    "name": "imagine",
                    "description": "Create an image",
                    
                }
            ]
        }
        mock_get_api_call.return_value = mock_response
        application_id, command = get_application_command()
        self.assertEqual(application_id, "1234567890")
        self.assertEqual(command["name"], "imagine")
        self.assertEqual(command["description"], "Create an image")

    @patch('seamless.utils.midjourney.api.get_api_call')
    def test_get_application_command_failure(self, mock_get_api_call):
        '''
        Test the get_application_command function when the API returns a 404 status code
        '''
        mock_response = Mock()
        mock_response.ok = False
        mock_get_api_call.return_value = mock_response

        # Check that an exception is raised
        with self.assertRaises(Exception) as context:
            get_application_command()

        self.assertEqual(str(context.exception), 'Unable to get application command')

    