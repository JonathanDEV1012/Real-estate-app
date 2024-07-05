
from config.mail.transactional_view import mailchimp_transactional_view

def send_view(request):
    # get user email, template from request
    return mailchimp_transactional_view()