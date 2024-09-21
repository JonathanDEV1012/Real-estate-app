from rest_framework import serializers
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.models import User
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.conf import settings
from django.urls import reverse
from config.mail import mailchimp_transactional_view

class PasswordResetSerializer(serializers.Serializer):
    email = serializers.CharField()

    def validate_email(self, value):
        try:
            user = User.objects.get(email=value)
        except User.DoesNotExist:
            raise serializers.ValidationError('No user associated with this email')
        return value
  
    def save(self):
        email = self.validated_data['email']
        user = User.objects.get(email=email)

        # Generate password reset token
        token = default_token_generator.make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))

        # Build the password reset URL
        reset_url = reverse('password-reset-confirm', kwargs={'uidb64': uid, 'token': token})
        reset_url = f"{settings.FRONT_END_URL}{reset_url}"  # Assuming you have a frontend URL to handle the reset

        # Send email
        mailchimp_transactional_view('password_reset', user, reset_url)