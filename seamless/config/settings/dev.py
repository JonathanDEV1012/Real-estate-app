"""
Django settings for Dev environment

(inherits settings from default.py)
"""

from .default import *
import os

ENV = 'dev'
DEBUG = True

FRONT_END_URL='http://localhost:3000'

POSTGRES_USER = os.environ.get('POSTGRES_USER', '')
POSTGRES_NAME = os.environ.get('POSTGRES_NAME', '')
POSTGRES_PASSWORD = os.environ.get('POSTGRES_PASSWORD')
POSTGRES_HOST = os.environ.get('POSTGRES_HOST')
# POSTGRES_DB = os.environ.get('POSTGRES_DB', '')
DJANGO_SUPERUSER_USERNAME=os.environ.get('DJANGO_SUPERUSER_USERNAME', '')
DJANGO_SUPERUSER_EMAIL=os.environ.get('DJANGO_SUPERUSER_EMAIL', '')
DJANGO_SUPERUSER_PASSWORD=os.environ.get('DJANGO_SUPERUSER_PASSWORD', '')
DJANGO_SECRET_KEY=os.environ.get('DJANGO_SECRET_KEY', '')



DATABASES = {
    # 'default': {
    #     'ENGINE': 'django.db.backends.postgresql',
    #     'NAME': "seamless_db", 
    #     'USER': "postgres",
    #     'PASSWORD': "1234",
    #     'HOST': "localhost",
    #     'PORT': 5432,
    #     'ATOMIC_REQUESTS': True  # Use transactions to roll back changes to database if exception produced
    # },
     'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': POSTGRES_NAME, 
        'USER': POSTGRES_USER,
        'PASSWORD': POSTGRES_PASSWORD,
        'HOST': POSTGRES_HOST,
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
DEFAULT_FILE_STORAGE = 'config.storage.MediaStorage'
AWS_MEDIA_LOCATION = 'media'
AWS_QUERYSTRING_AUTH = False

#Stripe
STRIPE_PRIVATE_KEY = os.environ.get('STRIPE_PRIVATE_KEY', '')
STRIPE_PUBLISHABLE_KEY = os.environ.get('STRIPE_PUBLISHABLE_KEY', '')
STRIPE_WEBHOOK_KEY = os.environ.get('STRIPE_WEBHOOK_KEY', '')

#MailChimp
MAILCHIMP_TRANSACTIONAL_API_KEY = os.environ.get('MAILCHIMP_TRANSACTIONAL_API_KEY', '')
# from decouple import config
# MAILCHIMP_TRANSACTIONAL_API_KEY = config('MAILCHIMP_TRANSACTIONAL_API_KEY', '')
# DJANGO_SECRET_KEY=config('DJANGO_SECRET_KEY', '')
# SECRET_KEY = config('DJANGO_SECRET_KEY', '')
