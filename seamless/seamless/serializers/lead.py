from rest_framework import serializers
from seamless.models import Lead

class LeadSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()
    name = serializers.CharField(max_length=100)
    industry = serializers.CharField(max_length=100)
    title = serializers.CharField(max_length=100)
    country = serializers.CharField(max_length=150)
    company = serializers.CharField(max_length=200)
    invited = serializers.BooleanField(read_only=True)

    class Meta:
        model = Lead
        fields= ['email', 'name', 'title', 'industry', 'country', 'company', 'invited']

    def create(self, validated_data):
        lead = Lead.objects.create(**validated_data)
        return lead
    


class LeadAnalyticsSerializer(serializers.Serializer):
    class Meta:
        model = Lead
        fields= '__all__'