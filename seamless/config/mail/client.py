import mailchimp_transactional
from django.conf import settings

mailchimp_client = mailchimp_transactional.Client(
    api_key=settings.MAILCHIMP_TRANSACTIONAL_API_KEY,
)