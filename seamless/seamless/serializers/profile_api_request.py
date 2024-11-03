from rest_framework import serializers
from seamless.models import ProfileAPIRequest, APIRequestImages

from .image import ImageSerializer
from .profile import ProfileSerializer


class ProfileAPIRequestSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer()
    prompt = serializers.CharField(max_length=500)
    type = serializers.CharField()
    credit_cost = serializers.IntegerField(read_only=True)
    generation_feedback = serializers.CharField(max_length=500)

    class Meta:
        model = ProfileAPIRequest
        fields = ['profile', 'prompt', 'id', 'type', 'credit_cost', 'generation_feedback']



class APIRequestImageSerializer(serializers.Serializer):
    image = ImageSerializer()
    profile_api_request = ProfileAPIRequestSerializer()
    positive_rating = serializers.BooleanField()
    downloaded = serializers.BooleanField()
   
    class Meta:
        model = APIRequestImages
        fields= ['image', 'profile_api_request', 'positive', 'downloaded']



