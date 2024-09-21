from django.http import JsonResponse
from mailchimp_transactional.api_client import ApiClientError
from .client import mailchimp_client
from .mail_content import get_email_content, get_email_template_content
# https://mailchimp.com/developer/transactional/api/messages/send-using-message-template/


def get_email_template(template):
    if template == 'password_reset':
        return 'Reset Your Password'
    else:
        return 'Your Seamless Studio Account Details Have Been Updated'


def mailchimp_transactional_view(template, user, url):
    mailchimp_template = get_email_template(template)
    mail_content = get_email_content(template, user.lead.email)
    mailchimp_template_content = get_email_template_content(template, user, url)
    try:
        response = mailchimp_client.messages.send_template({
            "template_name": mailchimp_template,
            "template_content": mailchimp_template_content,
            "message": mail_content,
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