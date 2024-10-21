from .client import mailchimp_client
from mailchimp_transactional.api_client import ApiClientError
from django.http import JsonResponse

def mailchimp_transactional_ping_view(request):
    try:
        mailchimp_client.users.ping()
        return JsonResponse({
            'detail': 'Everything is working fine',
        })
    except ApiClientError as error:
        return JsonResponse({
            'detail': 'Something went wrong',
            'error': error.text,
        })