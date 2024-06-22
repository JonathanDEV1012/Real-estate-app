
from mail.transactional_view import mailchimp_transactional_view

def send_view(request):
    return mailchimp_transactional_view()