from rest_framework import serializers
from seamless.models import User

class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    email = serializers.EmailField(max_length=500)
    username = serializers.CharField(max_length=500)

   
    class Meta:
        model = User
        fields= ['id', 'email', 'username']