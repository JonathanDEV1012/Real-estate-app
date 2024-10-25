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
    
    def get_profile(self, obj):           #return fields that are JSON-serializable,the ID or name of the Profile
        profile = self.context.get("profile")
        return profile.id if profile else None
    
    def get_plan(self, obj):              #return fields that are JSON-serializable,the ID or name of the Plan 
        plan = self.context.get("plan")
        return plan.id if plan else None
      
    def create(self, validated_data):                               
        # Retrieve the profile and plan from the context
        profile = self.context.get("profile")
        plan = self.context.get("plan")
        
        return ProfilePlan.objects.create(                  #ProfilePlan instance is created with the provided data and returned.
            profile=profile,
            plan=plan,
            payment_terms=validated_data['payment_terms'],
            start_at=validated_data['start_at'],
            renewal_at=validated_data['renewal_at'],
            is_active=validated_data['is_active'],
            next_payment_at=validated_data['next_payment_at']
        )