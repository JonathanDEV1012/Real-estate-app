from rest_framework import serializers
from seamless.models import Plan

class PlanSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    description = serializers.CharField(max_length=500)
    monthly_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    annual_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    annual_discount_rate = serializers.DecimalField(max_digits=5, decimal_places=2)
    features = serializers.ListField(child=serializers.CharField())
   
    class Meta:
        model = Plan
        fields= [
            'name', 'description', 'annual_price',
            'monthly_price', 'annual_discount',
            'features'
        ]

