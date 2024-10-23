import uuid
import boto3
import io
from django.conf import settings
from urllib.parse import urlparse

def s3_client():
    s3_client = boto3.client(
        's3',
        aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY
    )
    return s3_client


def upload_to_s3(file_content, file_name,file_extension):
    """
    Uploads file to S3 bucket
    Uploaded files are grouped into folders based on the file type
    for better organization.
    :param file_content: File content to be uploaded
    :param file_type: Type of file to be uploaded
    :param user_name: unique username of the user
    :return: S3 URL of the uploaded file
    """
    s3_object_key = None
    unique_identifier = str(uuid.uuid4())
    s3_object_key = f'profile-image/{file_name}/{unique_identifier}.{file_extension}'

    try:
        s3 = s3_client()
        s3_bucket = settings.AWS_STORAGE_BUCKET_NAME                               #should pass bucket name from settings.py
        print(s3_object_key) 
        s3.upload_fileobj(io.BytesIO(file_content), s3_bucket, s3_object_key)
        s3_url = f'https://{s3_bucket}.s3.amazonaws.com/{s3_object_key}'
        return s3_url
    except Exception as e:
        print(f"Failed to upload file to S3: {e}")
        raise e  