from allauth.account.views import PasswordResetView
from django.urls import reverse_lazy
from django.contrib.auth.forms import PasswordResetForm
from seamless.models import Profile
from mail.transactional_view import mailchimp_transactional_view

class CustomPasswordResetView(PasswordResetView):
    form_class = PasswordResetForm
    success_url = reverse_lazy('account_reset_password_done')

    def form_valid(self, form):
        response = super().form_valid(form)
        email = form.cleaned_data['email']
        try:
            user = Profile.objects.filter(user.lead.email==email)
            return mailchimp_transactional_view(user, 'password_reset')
        except:
            return 
        
