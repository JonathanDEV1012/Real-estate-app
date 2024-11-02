from django.test import TestCase
from unittest.mock import patch, Mock
from django.conf import settings
from io import BytesIO
from seamless.models import Image, Lead, Profile, ProfileAPIRequest, User, ProfileAPIRequest, APIRequestImages
from seamless.utils.midjourney.api import get_api_call, post_api_call, download_image_from_discord, save_image_to_model, save_image_to_profile, get_application_command, interactions_post, retrieve_image_commands

class FunctionCallTestCase(TestCase):
    '''
    Test cases for the functions in midjourney_api.py
    '''
    def setUp(self):
        self.lead = Lead.objects.create(name="Test Lead")  
        self.user = User.objects.create(username="testuser", email="testuser@example.com")  
        self.profile = Profile.objects.create(
            user=self.user,
            lead=self.lead,
            available_credits=10,
            is_active=True,
            stripe_customer_id="cus_test123"
        )
        self.profile_api_request = ProfileAPIRequest.objects.create(
            profile=self.profile,
            prompt="Test prompt",
            type="test_type",
            credit_cost=10.00,
            generation_feedback="Good",
            message_id="test_message_id"
        )  
        self.image = Image.objects.create(
            name="Test Image",
            url="https://example.com/test_image.jpg",
            size=500,
            width=800,
            height=600,
            is_public=True,
            rated_good=None,
            feedback_description=None
        )  # Create an Image instance
        self.msg_id = self.profile_api_request.message_id  # Use the message_id from the ProfileAPIRequest

    @patch('seamless.utils.midjourney.api.requests.get')  
    def test_get_api_call(self, mock_get):
        '''
        Test the get_api_call function
        '''
        mock_response = mock_get.return_value
        mock_response.status_code = 200                     # Mock status code as 200
        mock_response.json.return_value = {"success": True}
        url = "https://example.com/api"
        response = get_api_call(url)
        mock_get.assert_called_once_with(url, headers={"Authorization": settings.MIDJOURNEY_TOKEN_ID})
        self.assertEqual(response.status_code, 200)

        self.assertEqual(response.json(), {"success": True})


    @patch('seamless.utils.midjourney.api.requests.get')  
    def test_get_api_call_failure(self, mock_get):
        '''
        Test the get_api_call function when the API returns a 400 status code
        '''
        mock_response = mock_get.return_value
        mock_response.status_code = 404

        url = "http://example.com/api/test"
        response = get_api_call(url)
        mock_get.assert_called_once_with(url, headers={
            "Authorization": settings.MIDJOURNEY_TOKEN_ID
        })
        self.assertEqual(response.status_code, 404)


    def test_post_api_call(self):
        '''
        Test   the post_api_call function
        '''
        test_url = "https://httpbin.org/post"
        test_data = {"key": "value"}
        response = post_api_call(test_url, test_data)

        self.assertEqual(response.status_code, 200)
        response_json = response.json()
        self.assertEqual(response_json["form"], test_data) 
        self.assertEqual(response_json["headers"]["Authorization"], settings.MIDJOURNEY_TOKEN_ID) 
    
    @patch('seamless.utils.midjourney.api.requests.get')  
    def test_download_image_success(self, mock_get):
        '''
        Test the download_image_from_discord function when the API returns a 200 status code
        '''
        mock_get.return_value.status_code = 200
        mock_get.return_value.content = b'image data'

        url = "https://example.com/image.jpg"
        result = download_image_from_discord(url)

        # Check that the result is a BytesIO instance with correct content
        self.assertIsInstance(result, BytesIO)
        self.assertEqual(result.getvalue(), b'image data')

    @patch('seamless.utils.midjourney.api.requests.get') 
    def test_download_image_failure(self, mock_get):
        '''
        Test the download_image_from_discord function when the API returns a 404 status code
        '''
        mock_get.return_value.status_code = 404
        url = "https://example.com/image.jpg"
        result = download_image_from_discord(url)
        self.assertFalse(result)

    def test_save_image_model_success(self):
        '''
        Test the save_image_to_model function when the API returns a 200 status code
        '''
        s3_url = "https://example-bucket.s3.amazonaws.com/test-image.jpg"
        filename = "test-image.jpg"
        width = 800
        height = 600
        size = 1024

        image = save_image_to_model(s3_url, filename, width, height, size)

        # Verify the Image object was created and saved correctly
        self.assertIsNotNone(image.id)  # Check if image was saved and has an ID
        self.assertEqual(image.url, s3_url)
        self.assertEqual(image.name, filename)
        self.assertEqual(image.width, width)
        self.assertEqual(image.height, height)
        self.assertEqual(image.size, size)    

    @patch('seamless.models.image.Image.save')  
    def test_save_image_model_failure(self, mock_save):
        '''
        Test the save_image_to_model function when the API returns a 200 status code
        '''
        s3_url = "https://example-bucket.s3.amazonaws.com/test-image.jpg"
        filename = "test-image.jpg"
        width = 800
        height = 600
        size = 1024
        mock_save.side_effect = Exception("Database error")
        image = save_image_to_model(s3_url, filename, width, height, size)

        # Verify that the function returns None (or you can return False as per your implementation)
        self.assertIsNone(image)

    
    @patch('seamless.models.APIRequestImages.objects.get')
    def test_save_image_profile_success(self, mock_get):
        '''
        Test the save_image_to_profile function when the API returns a 200 status code
        '''
        mock_get.return_value = self.profile_api_request
        result = save_image_to_profile(self.image, self.msg_id)
        mock_get.assert_called_once_with(message_id=self.msg_id)
        self.assertTrue(result)

        saved_image = APIRequestImages.objects.filter(
            profile_api_request=self.profile_api_request,
            image=self.image
        ).first()
        self.assertIsNotNone(saved_image)

    @patch('seamless.models.APIRequestImages.objects.get')
    def test_save_image_profile_failure(self, mock_get):
        '''
        Test the save_image_to_profile function when the API returns a 200 status code
        '''
        mock_get.side_effect = APIRequestImages.DoesNotExist
        result = save_image_to_profile(self.image, self.msg_id)

        mock_get.assert_called_once_with(message_id=self.msg_id)

        # Verify that the function returns False on failure
        self.assertFalse(result)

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

    @patch('seamless.utils.midjourney.api.get_application_command')
    @patch('seamless.utils.midjourney.api.post_api_call')
    def test_interactions_post_success(self, mock_post_api_call, mock_get_application_command):
        # Mock the return value for get_application_command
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
        self.assertIsNotNone(result) 
        self.assertTrue(result.ok)  
        self.assertEqual(result.json(), {"message": "success", "id": "message_id"})  
        mock_get_application_command.assert_called_once()  # Check that the command was fetched
        self.assertEqual(mock_post_api_call.call_count, 1)  

    @patch('seamless.utils.midjourney.api.get_application_command')
    @patch('seamless.utils.midjourney.api.post_api_call')
    def test_interactions_post_failure(self, mock_post_api_call, mock_get_application_command):
        # Mock the return value for get_application_command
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

    # @patch('seamless.utils.midjourney.api.get_api_call')
    # @patch('seamless.utils.midjourney.api.download_image_from_discord')
    # @patch('config.utils.upload_to_storage')
    # @patch('seamless.utils.midjourney.api.save_image_to_model')
    # @patch('seamless.utils.midjourney.api.save_image_to_profile')
    # @patch('config.utils.generate_presigned_url')
    # def test_retrieve_image_commands_success(self, mock_generate_presigned_url, 
    #         mock_save_image_to_profile, 
    #         mock_save_image_to_model, 
    #         mock_upload_to_storage, 
    #         mock_download_image_from_discord, 
    #         mock_get_api_call):

    #     # Mocking API call response
    #     mock_response = Mock()
    #     mock_response.ok = True
    #     mock_response.json.return_value = [{
    #         'id': '123456789',
    #         'attachments': [{
    #             'url': 'https://example.com/image.jpg',
    #             'size': 12345,
    #             'width': 800,
    #             'height': 600,
    #             'filename': 'image.jpg',
    #         }],
    #         'components': []  # Set to empty list for immediate processing
    #     }]
    #     mock_get_api_call.return_value = mock_response

    #     # Mocking other functionality
    #     mock_download_image_from_discord.return_value = 'path/to/downloaded_image.jpg'
    #     mock_upload_to_storage.return_value = 'https://s3.amazonaws.com/mybucket/image.jpg'
    #     mock_save_image_to_model.return_value = True
    #     mock_save_image_to_profile.return_value = True
    #     mock_generate_presigned_url.return_value = 'https://example.com/presigned-url'
        
    #     # Call the function
    #     result = retrieve_image_commands()
    #     print("result", result)
    #     # Assertions
    #     self.assertEqual(result, 'https://example.com/presigned-url')  # Check the final result
    #     mock_get_api_call.assert_called_once()  
    #     mock_download_image_from_discord.assert_called_once_with('https://example.com/image.jpg')
    #     mock_upload_to_storage.assert_called_once_with('path/to/downloaded_image.jpg', 'image.jpg')
    #     mock_save_image_to_model.assert_called_once()
    #     mock_save_image_to_profile.assert_called_once()
    #     mock_generate_presigned_url.assert_called_once_with('image.jpg')
