"""
Django settings for Dev environment

(inherits settings from default.py)
"""

from .default import *

ENV = 'dev'
DEBUG = True

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'postgres', 
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'seamless_db',
        'PORT': 5432,
        'ATOMIC_REQUESTS': True  # Use transactions to roll back changes to database if exception produced
    }
}

# django-storages S3 config
AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID', '')
AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY', '')
AWS_STORAGE_BUCKET_NAME = 'seamless-cms-dev-bucket'
AWS_DEFAULT_ACL = None
AWS_S3_OBJECT_PARAMETERS = {
    "CacheControl": "max-age=86400",
}
AWS_S3_REGION_NAME = "us-west-1"
AWS_S3_SIGNATURE_VERSION = "s3v4"
AWS_LOCATION = "static"

AWS_STATIC_LOCATION = 'static'
STATICFILES_STORAGE = 'storages.backends.s3boto3.S3StaticStorage'
DEFAULT_FILE_STORAGE = 'seamless.storage.MediaStorage'
AWS_MEDIA_LOCATION = 'media'
AWS_QUERYSTRING_AUTH = False