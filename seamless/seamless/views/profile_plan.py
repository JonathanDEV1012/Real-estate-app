from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from django.conf import settings
from django.shortcuts import get_object_or_404

from seamless.models import ProfilePlan, Profile, Plan
from seamless.serializers import ProfilePlanSerializer, ProfilePlanSignupSerializer

from django.core.exceptions import MultipleObjectsReturned

import logging
logger = logging.getLogger(__name__)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_active_plan_by_profile(request, id):
    profile = get_object_or_404(Profile, pk=id)
    print("Profile: ", profile.user)
    print("Request User: ", request.user)
    if profile.user != request.user:
       print("Request User: ", request.user)
       return Response(status=status.HTTP_401_UNAUTHORIZED)
    try:
        profile_plan = ProfilePlan.objects.get(profile=profile, is_active=True)
        return Response(ProfilePlanSerializer(profile_plan).data, status=status.HTTP_200_OK)
    except:
        return Response({"error": "No active plan found"}, status=status.HTTP_400_BAD_REQUEST)


# Revise with Stripe details
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_plan(request, id):
    profile = get_object_or_404(Profile, pk=id)
    try:
        profile_plans = ProfilePlan.objects.filter(profile=profile, is_active=True)
        if not profile_plans.exists():
            return Response({"error": "No active plan found"}, status=status.HTTP_400_BAD_REQUEST)
        for profile_plan in profile_plans:
            profile_plan.is_active = False
            profile_plan.save()
            profile_plan.refresh_from_db()                         # TO DO: Cancel_at & cancellation_date logic

        return Response(ProfilePlanSerializer(profile_plan).data, status=status.HTTP_200_OK)
    
    except MultipleObjectsReturned:
        return Response({"error": "Multiple active plans found. Cannot cancel."}, status=status.HTTP_409_CONFLICT)
    except Exception as e:
        import traceback
        traceback.print_exc()
        logger.error("Unable to cancel plan")
        return Response({"error": "Unable to cancel plan"}, status=status.HTTP_410_GONE)



# Revise with Stripe details
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def signup_plan(request, id, plan_id):
    profile = get_object_or_404(Profile, pk=id)
    plan_id = get_object_or_404(Plan, pk=plan_id)
    serializer = ProfilePlanSignupSerializer(data=request.data, context={
        'profile': profile,
        'plan': plan_id               #"ProfilePlan.plan" must be a "Plan" instance
    })
    if serializer.is_valid(raise_exception=True):
      serializer.save()
      return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_422_UNPROCESSABLE_ENTITY)
