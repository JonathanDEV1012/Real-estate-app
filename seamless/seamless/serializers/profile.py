from rest_framework import serializers
from seamless.seamless.models import Profile
from .lead import LeadSerializer

class ProfileSerializer(serializers.Serializer):
    lead = LeadSerializer()
    initial_credits = serializers.IntegerField(read_only=True)

    class Meta:
        model = Profile
        fields= ['lead', 'name', 'title', 'industry', 'country', 'company']




class ProfileAnalyticsSerializer(serializers.Serializer):
    class Meta:
        model = Profile
        fields= '__all__'