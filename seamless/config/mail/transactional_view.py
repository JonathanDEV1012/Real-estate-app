from django.http import JsonResponse
from mailchimp_transactional.api_client import ApiClientError
from client import mailchimp_client
from .mail_content import reset_password
# https://mailchimp.com/developer/transactional/api/messages/send-using-message-template/

def mailchimp_transactional_view(user_email, template):
    try:
        response = mailchimp_client.messages.send_template({
            "template_name": "template_name",
            "template_content": [{}],
            "message": reset_password,
        })
        return JsonResponse({
            'detail': 'Email has been sent',
            'response': response,
        })
    except ApiClientError as error:
        return JsonResponse({
            'detail': 'Something went wrong',
            'error': error.text,
        })