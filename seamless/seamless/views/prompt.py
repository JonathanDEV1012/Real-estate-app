from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from django.conf import settings
from django.shortcuts import get_object_or_404

from seamless.models import Prompt
from seamless.serializers import (
  PromptSerializer
)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_prompts(request):
    paginator = PageNumberPagination()
    paginator.page_size = settings.PAGE_SIZE
    
    prompts = Prompt.objects.all()
    result_page = paginator.paginate_queryset(prompts, request)
    serializer = PromptSerializer(result_page, many=True)
    if serializer.data:
      return paginator.get_paginated_response(serializer.data)
    # else:
    #    return paginator.get_paginated_response(serializer.errors)  #TODO: Handle errors by manually modifying model validation
    

