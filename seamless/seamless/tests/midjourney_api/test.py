from django.test import TestCase
from unittest.mock import patch
from django.conf import settings
from io import BytesIO
from seamless.models import Image, Lead, Profile, ProfileAPIRequest, User, ProfileAPIRequest, APIRequestImages
from seamless.utils.midjourney.api import get_api_call, post_api_call, download_image_from_discord, save_image_to_model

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

    
    