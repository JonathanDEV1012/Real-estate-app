"""
Django settings for Staging environment

(inherits settings from default.py)
"""

from .default import *

ENV = 'staging'
DEBUG = True

CSRF_TRUSTED_ORIGINS = ["https://staging-api.seamless-studio.com", "https://*.staging-api.seamless-studio.com"]
FRONT_END_URL=''

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME', ''), 
        'USER': os.environ.get('DB_USER', ''),
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': os.environ.get('DB_HOST', ''),
        'PORT': os.environ.get('DB_PORT', ''),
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
DEFAULT_FILE_STORAGE = 'config.storage.MediaStorage'
AWS_MEDIA_LOCATION = 'media'
AWS_QUERYSTRING_AUTH = False

#Stripe
STRIPE_PRIVATE_KEY = os.environ.get('STRIPE_PRIVATE_KEY', '')
STRIPE_PUBLISHABLE_KEY = os.environ.get('STRIPE_PUBLISHABLE_KEY', '')
STRIPE_WEBHOOK_KEY = os.environ.get('STRIPE_WEBHOOK_KEY', '')

#MailChimp
MAILCHIMP_TRANSACTIONAL_API_KEY = os.environ.get('MAILCHIMP_TRANSACTIONAL_API_KEY', '')