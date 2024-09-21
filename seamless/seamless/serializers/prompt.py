from rest_framework import serializers
from seamless.models import Prompt

class PromptSerializer(serializers.Serializer):
    style = serializers.CharField(max_length=500)
    object = serializers.CharField(max_length=500)
    prompt = serializers.CharField(max_length=500)
    is_active = serializers.BooleanField()
    is_test = serializers.BooleanField()
    order = serializers.IntegerField()
   
    class Meta:
        model = Prompt
        fields= ['style', 'object', 'prompt', 'is_active', 'is_test', 'order']