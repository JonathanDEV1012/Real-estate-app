from rest_framework import serializers
from seamless.models import Image

class ImageSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    image = serializers.ImageField()
    is_public = serializers.BooleanField()
    rated_good = serializers.BooleanField()
    feedback_description = serializers.CharField(max_length=500)

    class Meta:
        model = Image
        fields= ['id', 'name', 'image', 'is_public', 'rated_good', 'feedback_description']

