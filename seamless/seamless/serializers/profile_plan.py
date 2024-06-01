from rest_framework import serializers
from seamless.models import ProfilePlan
from .profile import ProfileSerializer
from .plan import PlanSerializer

class ProfilePlanSerializer(serializers.Serializer):
    plan = PlanSerializer()
    profile = ProfileSerializer()
    payment_terms = serializers.CharField()
    start_at = serializers.DateField()
    renewal_at = serializers.DateField()
    is_active = serializers.BooleanField()
    cancel_at = serializers.DateField()
    cancelled_at = serializers.DateField()
    last_payment_at = serializers.DateField()
    next_payment_at = serializers.DateField()
   
    class Meta:
        model = ProfilePlan
        fields= [
            'plan', 'profile', 'payment_terms',
            'start_at', 'renewal_at', 'is_active',
            'cancel_at', 'cancelled_at', 'last_payment_at',
            'next_payment_at'
        ]


class ProfilePlanSignupSerializer(serializers.Serializer):
    plan = serializers.SerializerMethodField()
    profile = serializers.SerializerMethodField()
    payment_terms = serializers.CharField()
    start_at = serializers.DateField()
    renewal_at = serializers.DateField()
    is_active = serializers.BooleanField()
    next_payment_at = serializers.DateField()
   
    class Meta:
        model = ProfilePlan
        fields= [
            'plan', 'profile', 'payment_terms',
            'start_at', 'renewal_at', 'is_active',
            'next_payment_at'
        ]
    
    def get_profile(self, obj):
        profile = self.context.get("profile")
        return profile
    
    def get_plan(self, obj):
        plan = self.context.get("plan")
        return plan
