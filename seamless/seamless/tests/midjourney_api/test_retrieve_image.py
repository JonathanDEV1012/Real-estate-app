import time
from django.test import TestCase
from unittest.mock import patch, Mock, MagicMock
from io import BytesIO
from seamless.utils.midjourney.api import retrieve_image_commands


class TestRetrieveImage(TestCase):
    '''
    Test cases for the retrieve_image_commands function in the midjourney_api module.
    '''
    @patch('seamless.utils.midjourney.api.get_api_call')
    @patch('seamless.utils.midjourney.api.download_image_from_discord')
    @patch('seamless.utils.midjourney.api.upload_to_storage')
    @patch('seamless.utils.midjourney.api.save_image_to_model')
    @patch('seamless.utils.midjourney.api.save_image_to_profile')
    @patch('seamless.utils.midjourney.api.generate_presigned_url')

    def test_retrieve_image_successful_flow(
        self,
        mock_generate_presigned_url,
        mock_save_image_to_profile,
        mock_save_image_to_model,
        mock_upload_to_storage,    
        mock_download_image_from_discord,
        mock_get_api_call,
    ):
        # Set up mock responses for each function in the successful flow
        mock_response = MagicMock()
        mock_response.ok = True
        mock_response.json.return_value = [
            {
                "id": "123",
                "attachments": [
                    {
                        "url": "http://example.com/image.jpg",
                        "size": 1234,
                        "width": 800,
                        "height": 600,
                        "filename": "image.jpg"
                    }
                ],
                "components": []
            }
        ]
        
        # Assign the mock response to the mock_get_api_call
        mock_get_api_call.return_value = mock_response
        mock_download_image_from_discord.return_value = BytesIO(b"fake image data")
        mock_upload_to_storage.return_value = "https://s3.amazonaws.com/bucket_name/image.jpg"
        mock_save_image_to_model.return_value = MagicMock(id=1)
        mock_save_image_to_profile.return_value = True

        mock_generate_presigned_url.return_value = (
            "https://s3.amazonaws.com/bucket_name/image.jpg?"
            "AWSAccessKeyId=ACCESSKEYID&Signature=SIGNATURE&Expires=EXPIRES"
        )
        expected_result = (
            "https://s3.amazonaws.com/bucket_name/image.jpg?"
            "AWSAccessKeyId=ACCESSKEYID&Signature=SIGNATURE&Expires=EXPIRES"
        )
        # Call the function that uses get_api_call
        result = retrieve_image_commands()
        self.assertEqual(result, expected_result)
        mock_get_api_call.assert_called_once()
        mock_download_image_from_discord.assert_called_once()
        mock_upload_to_storage.assert_called_once()
        mock_save_image_to_model.assert_called_once()
        mock_save_image_to_profile.assert_called_once()
        mock_generate_presigned_url.assert_called_once_with("image.jpg")

    @patch('seamless.utils.midjourney.api.get_api_call')
    def test_retrieve_image_commands_failure(self, mock_get_api_call):
        
        mock_response = MagicMock()
        mock_response.ok = False
        mock_response.text = "Forbidden"  # Simulate an error message from the API
        mock_get_api_call.return_value = mock_response

        response = retrieve_image_commands()
        expected_response = {'Error': 'Unable to return image command'}
        self.assertEqual(response, expected_response)
        mock_get_api_call.assert_called_once()  

    @patch('seamless.utils.midjourney.api.get_api_call')
    def test_image_url_not_received_exception(self, mock_get_api_call):
        # Create a mock response with an empty attachments list
        mock_response = MagicMock()
        mock_response.ok = True
        mock_response.json.return_value = [
            {
                "id": "123",
                "attachments": [],  # Empty attachments list to trigger the exception
                "components": []
            }
        ]
        mock_get_api_call.return_value = mock_response
        with self.assertRaises(Exception) as context:
            retrieve_image_commands()
        self.assertEqual(str(context.exception), "Image url not received from Midjourney")
    

    @patch('seamless.utils.midjourney.api.get_api_call')
    def test_message_id_not_received_exception(self, mock_get_api_call):
        mock_response = MagicMock()
        mock_response.ok = True
        mock_response.json.return_value = [
            {
                # "id" key is missing to trigger the exception
                "attachments": [
                    {
                        "url": "http://example.com/image.jpg",
                        "size": 1234,
                        "width": 800,
                        "height": 600,
                        "filename": "image.jpg"
                    }
                ],
                "components": []
            }
        ]
        mock_get_api_call.return_value = mock_response
        with self.assertRaises(Exception) as context:
            retrieve_image_commands()
        self.assertEqual(str(context.exception), "Msg Id not received")

    @patch('seamless.utils.midjourney.api.get_api_call')
    @patch('seamless.utils.midjourney.api.download_image_from_discord')
    def test_retrieve_image_commands_download_failure(self, mock_download_image, mock_get_api_call):
        
        mock_get_api_call.return_value.ok = True
        mock_get_api_call.return_value.json.return_value = [{
            'id': '12345',
            'components': [],  # Ensure no components to allow it to reach the download step
            'attachments': [{'url': 'https://dummyurl.com/image', 
                             'size': 1024, 
                             'width': 100, 
                             'height': 100, 
                             'filename': 'image.png'}]
        }]

        mock_download_image.return_value = False
        with self.assertRaises(Exception) as context:
            retrieve_image_commands()
        self.assertEqual(str(context.exception), "Failed to download image from midjourney")

    @patch('seamless.utils.midjourney.api.get_api_call')
    @patch('seamless.utils.midjourney.api.download_image_from_discord')
    @patch('seamless.utils.midjourney.api.upload_to_storage')
    def test_failed_to_upload_to_s3(self, mock_upload_to_storage, mock_download_image_from_discord, mock_get_api_call):
       
        mock_response = MagicMock()
        mock_response.ok = True
        mock_response.json.return_value = [
            {
                "id": "123",
                "attachments": [
                    {
                        "url": "https://example.com/image.jpg",
                        "size": 1234,
                        "width": 800,
                        "height": 600,
                        "filename": "image.jpg"
                    }
                ],
                "components": []
            }
        ]
        mock_get_api_call.return_value = mock_response
        mock_download_image_from_discord.return_value = MagicMock()
        mock_upload_to_storage.return_value = None
        with self.assertRaises(Exception) as context:
            retrieve_image_commands()
        self.assertEqual(str(context.exception), "Failed to upload file to S3")

    @patch('seamless.utils.midjourney.api.get_api_call')
    @patch('seamless.utils.midjourney.api.download_image_from_discord')
    @patch('seamless.utils.midjourney.api.upload_to_storage')
    @patch('seamless.utils.midjourney.api.save_image_to_model')
    @patch('seamless.utils.midjourney.api.save_image_to_profile')
    def test_failed_to_save_image_to_profile(self, mock_save_image_to_profile, mock_save_image_to_model, 
        mock_upload_to_storage, mock_download_image_from_discord, 
        mock_get_api_call):

        mock_response = MagicMock()
        mock_response.ok = True
        mock_response.json.return_value = [
            {
                "id": "123",
                "attachments": [
                    {
                        "url": "https://example.com/image.jpg",
                        "size": 1234,
                        "width": 800,
                        "height": 600,
                        "filename": "image.jpg"
                    }
                ],
                "components": []
            }
        ]
        mock_get_api_call.return_value = mock_response
        mock_download_image_from_discord.return_value = MagicMock()
        mock_upload_to_storage.return_value = "https://example.com/uploaded_image.jpg"
        mock_save_image_to_model.return_value = True
        mock_save_image_to_profile.return_value = None
        with self.assertRaises(Exception) as context:
            retrieve_image_commands()
        self.assertEqual(str(context.exception), "Failed to save image file to profile api request")
    
    @patch('seamless.utils.midjourney.api.get_api_call')
    @patch('seamless.utils.midjourney.api.download_image_from_discord')
    @patch('seamless.utils.midjourney.api.upload_to_storage')
    @patch('seamless.utils.midjourney.api.save_image_to_model')
    @patch('seamless.utils.midjourney.api.save_image_to_profile')
    def test_failed_to_save_uploaded_file_to_image_model(self, mock_save_image_to_profile, 
        mock_save_image_to_model, 
        mock_upload_to_storage, 
        mock_download_image_from_discord, 
        mock_get_api_call):

        mock_response = MagicMock()
        mock_response.ok = True
        mock_response.json.return_value = [
            {
                "id": "123",
                "attachments": [
                    {
                        "url": "https://example.com/image.jpg",
                        "size": 1234,
                        "width": 800,
                        "height": 600,
                        "filename": "image.jpg"
                    }
                ],
                "components": []
            }
        ]
        mock_get_api_call.return_value = mock_response
        mock_download_image_from_discord.return_value = MagicMock()
        mock_upload_to_storage.return_value = "https://example.com/uploaded_image.jpg"

        mock_save_image_to_model.return_value = False
        mock_save_image_to_profile.return_value = True
        with self.assertRaises(Exception) as context:
            retrieve_image_commands()
        self.assertEqual(str(context.exception), "Failed to save uploaded file to image model")


    @patch('seamless.utils.midjourney.api.get_api_call')
    @patch('seamless.utils.midjourney.api.download_image_from_discord')
    @patch('seamless.utils.midjourney.api.upload_to_storage')
    @patch('seamless.utils.midjourney.api.save_image_to_model')
    @patch('seamless.utils.midjourney.api.save_image_to_profile')
    @patch('seamless.utils.midjourney.api.generate_presigned_url')
    def test_failed_to_get_presigned_url(self, mock_generate_presigned_url, 
        mock_save_image_to_profile, 
        mock_save_image_to_model, 
        mock_upload_to_storage, 
        mock_download_image_from_discord, 
        mock_get_api_call):

        mock_response = MagicMock()
        mock_response.ok = True
        mock_response.json.return_value = [
            {
                "id": "123",
                "attachments": [
                    {
                        "url": "https://example.com/image.jpg",
                        "size": 1234,
                        "width": 800,
                        "height": 600,
                        "filename": "image.jpg"
                    }
                ],
                "components": []
            }
        ]
        mock_get_api_call.return_value = mock_response
        mock_download_image_from_discord.return_value = MagicMock()
        mock_upload_to_storage.return_value = "https://example.com/uploaded_image.jpg"
        mock_save_image_to_model.return_value = True
        mock_save_image_to_profile.return_value = True   # Mock save_image_to_profile to return True (simulate successful save)
        mock_generate_presigned_url.return_value = None      # Mock generate_presigned_url to return None to simulate a failure
        with self.assertRaises(Exception) as context:
            retrieve_image_commands()
        self.assertEqual(str(context.exception), "Failed to get presigned url for: image.jpg")


    @patch('seamless.utils.midjourney.api.get_api_call')
    def test_retrieve_image_commands_empty_data(self, mock_get_api_call):
        mock_get_api_call.return_value.ok = True
        mock_get_api_call.return_value.json.return_value = []
        result = retrieve_image_commands()
        self.assertIsNone(result)

    @patch('seamless.utils.midjourney.api.get_api_call')
    def test_retrieve_image_commands_no_valid_data(self, mock_get_api_call):
        mock_get_api_call.return_value.ok = True
        mock_get_api_call.return_value.json.return_value = [
            {'id': '123', 'components': []}  
        ]

        with self.assertRaises(Exception) as context:
            retrieve_image_commands()
        self.assertTrue('Image url not received from Midjourney' in str(context.exception))

    @patch('seamless.utils.midjourney.api.get_api_call')
    def test_retrieve_image_commands_api_failure(self, mock_get_api_call):
        mock_get_api_call.return_value.ok = False
        result = retrieve_image_commands()
        self.assertEqual(result, {'Error': 'Unable to return image command'})

   