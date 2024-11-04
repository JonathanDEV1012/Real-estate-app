from django.test import TestCase
from unittest.mock import patch
from botocore.exceptions import ClientError
from config.utils.storage import generate_presigned_url, bucket_name
import unittest

class TestGeneratePresignedURL(unittest.TestCase):
    
    @patch('config.utils.storage.BOTO_CLIENT')
    def test_generate_presigned_url_success(self, mock_boto_client):
        '''
        Test generate_presigned_url method when the presigned URL is generated successfully.
        '''
        bucket_name = 'seamless-cms-dev-bucket'
        file_name = 'test_file.txt'
        expected_url = 'https://seamless-cms-dev-bucket.s3.amazonaws.com/test_file.txt?AWSAccessKeyId=ACCESSKEYID&Expires=EXPIRES&Signature=SIGNATURE'
        
        mock_boto_client.generate_presigned_url.return_value = expected_url
        
        result = generate_presigned_url(file_name)
        self.assertEqual(result, expected_url)
        mock_boto_client.generate_presigned_url.assert_called_once_with(
            'get_object',
            Params={'Bucket': bucket_name, 'Key': file_name},
            ExpiresIn=3600
        )

    @patch('config.utils.storage.BOTO_CLIENT')
    def test_generate_presigned_url_client_error(self, mock_boto_client):
        '''
        Test generate_presigned_url method when the client raises a ClientError.
        '''
        file_name = 'test_file.txt'
        mock_boto_client.generate_presigned_url.side_effect = ClientError(
            {"Error": {"Code": "404", "Message": "Not Found"}},
            "GeneratePresignedUrl"
        )
        
        result = generate_presigned_url(file_name)
        self.assertIsNone(result)
        mock_boto_client.generate_presigned_url.assert_called_once_with(
            'get_object',
            Params={'Bucket': 'seamless-cms-dev-bucket', 'Key': file_name},
            ExpiresIn=3600
        )