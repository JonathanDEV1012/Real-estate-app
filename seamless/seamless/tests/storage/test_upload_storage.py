from unittest import TestCase
from unittest.mock import patch, MagicMock
from io import BytesIO
from botocore.exceptions import ClientError 
from config.utils.storage import upload_to_storage  

class UploadToStorageTestCase(TestCase):

    @patch('config.utils.storage.BOTO_CLIENT')  
    def test_upload_to_storage_success(self, mock_boto_client):
        '''
        Test if the function returns the correct URL after successful upload to S3
        '''
        mock_s3_client = MagicMock()
        mock_boto_client.upload_fileobj = mock_s3_client.upload_fileobj
        mock_boto_client.upload_fileobj.return_value = None  

        file_content = b"test content"
        file_obj = BytesIO(file_content)
        file_name = "test_file.txt"
        bucket_name = 'seamless-cms-dev-bucket'

        response_url = upload_to_storage(file_obj, file_name)
        expected_url = f"https://{bucket_name}.s3.amazonaws.com/{file_name}"

        # Check if upload was successful and URL is correct
        mock_boto_client.upload_fileobj.assert_called_once_with(file_obj, bucket_name, file_name)
        self.assertEqual(response_url, expected_url)

    @patch('config.utils.storage.BOTO_CLIENT') 
    def test_upload_to_storage_client_error(self, mock_boto_client):
        '''
        Test if the function returns None when ClientError is raised
        '''
        mock_boto_client.upload_fileobj.side_effect = ClientError(
            error_response={"Error": {"Code": "500", "Message": "Internal Server Error"}},
            operation_name="upload_fileobj"
        )

        file_content = b"test content"
        file_obj = BytesIO(file_content)
        file_name = "test_file.txt"

        # Call the function and expect None due to ClientError
        response_url = upload_to_storage(file_obj, file_name)
        self.assertIsNone(response_url)