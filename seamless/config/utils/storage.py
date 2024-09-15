
from django.conf import settings
from botocore.exceptions import ClientError

from config.storage import BOTO_CLIENT

bucket_name = settings.AWS_STORAGE_BUCKET_NAME

def upload_to_storage(file_obj, file_name):
  try:
    BOTO_CLIENT.upload_fileobj(
      file_obj,
      bucket_name,
      file_name,
    )
  except ClientError as e:
    print(e)
    return None
  return f"https://{bucket_name}.s3.amazonaws.com/{file_name}"


def generate_presigned_url(file_name, expiration=3600):
  try:
      response = BOTO_CLIENT.generate_presigned_url(
        'get_object',
        Params={
           'Bucket': bucket_name,
           'Key': file_name},
        ExpiresIn=expiration)
  except ClientError as e:
      print(e)
      return None
  return response