from rest_framework import serializers
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode
from seamless.models import User
from rest_framework.authtoken.models import Token

class PasswordResetConfirmSerializer(serializers.Serializer):
    uidb64 = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(min_length=8)

    def validate(self, attrs):
        try:
            # Decode the user ID
            uid = urlsafe_base64_decode(attrs['uidb64']).decode()
            user = User.objects.get(pk=uid)
        except (User.DoesNotExist, ValueError, TypeError, OverflowError):
            raise serializers.ValidationError('Invalid user')

        # Check the token validity
        # if not default_token_generator.check_token(user, attrs['token']):
        #     raise serializers.ValidationError('Invalid or expired token')

        # attrs['user'] = user
        # return attrs

        token_key = attrs['token']
        try:
            token = Token.objects.get(key = token_key, user=user)
        except Token.DoesNotExist:
            raise serializers.ValidationError('Invalid token or expired token')
        
        attrs['user'] = user
        return attrs
    
    def save(self):
        user = self.validated_data['user']
        user.set_password(self.validated_data['new_password'])
        user.save()