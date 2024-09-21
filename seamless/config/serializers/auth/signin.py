from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from seamless.models import Profile

class SignInSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        user = authenticate(username=username, password=password)

        if user is None:
            raise serializers.ValidationError("Invalid username or password")
        
        profile = Profile.objects.get(user=user)

        token, _ = Token.objects.get_or_create(user=user)

        return {
            'user': user,
            'profile': profile,
            'token': token.key
        }