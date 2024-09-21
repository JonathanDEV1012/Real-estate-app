from rest_framework import serializers
from seamless.models import (
  Profile, ProfileImages, 
  ProfileLogins, ProfilePlan,
)
from .lead import LeadSerializer
from .image import ImageSerializer
from .user import UserSerializer

class ProfileSerializer(serializers.Serializer):
    lead = LeadSerializer()
    user = UserSerializer()
    initial_credits = serializers.IntegerField(read_only=True)
    is_active = serializers.BooleanField()
   
    class Meta:
        model = Profile
        fields= ['lead', 'intial_credits', 'is_active']



class ProfileAnalyticsSerializer(serializers.Serializer):
    num_images = serializers.SerializerMethodField()
    num_logins = serializers.SerializerMethodField()
    has_active_plan = serializers.SerializerMethodField()


    class Meta:
        model = Profile
        fields= '__all__'
    
    def get_num_images(self, obj):
        return len(ProfileImages.filter(profile=obj))
    
    def get_num_login(self, obj):
        return len(ProfileLogins.filter(profile=obj))

    def get_has_active_plan(self, obj):
        plan = ProfilePlan.filter(profile=obj, is_active=True)
        if plan.exists():
            return True
        return False
    


class ProfileImageSerializer(serializers.Serializer):
    profile = ProfileSerializer()
    image = ImageSerializer()
    active = serializers.BooleanField()
    uploaded_date = serializers.DateTimeField()

    class Meta:
        model = ProfileImages
        fields = '__all__'
