from rest_framework import serializers
from seamless.models import Profile, Lead, User

class SignUpSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        # lead = Lead.objects.filter(email=validated_data['email'])
        # if not lead:
        #     raise Exception('Lead not found, need to use the same email')
      
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        
        profile = Profile.objects.create(user=user)
        
        return profile