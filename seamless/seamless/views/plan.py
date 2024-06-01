from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from django.conf import settings
from django.shortcuts import get_object_or_404

from seamless.models import Plan
from seamless.serializers import PlanSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def get_plans(request):
    paginator = PageNumberPagination()
    paginator.page_size = settings.PAGE_SIZE
    
    plans = Plan.objects.all()
    result_page = paginator.paginate_queryset(plans, request)
    serializer = PlanSerializer(result_page, many=True)
    if serializer.data:
      return paginator.get_paginated_response(serializer.data)
    else:
       return paginator.get_paginated_response(serializer.error)
    


@api_view(['GET'])
@permission_classes([AllowAny])
def get_plan(request, id):
    profile = get_object_or_404(Plan, pk=id)
    return Response(PlanSerializer(profile).data, status=status.HTTP_200_OK)