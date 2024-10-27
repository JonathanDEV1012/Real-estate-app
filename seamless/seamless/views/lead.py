from rest_framework.decorators import api_view, permission_classes, renderer_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from django.conf import settings
from django.shortcuts import get_list_or_404, get_object_or_404

from seamless.models import Lead
from seamless.serializers import LeadAnalyticsSerializer, LeadSerializer
from seamless.utils.lead import invite_lead_to_onboard

import logging
logger = logging.getLogger(__name__)

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def get_leads(request):
    paginator = PageNumberPagination()
    paginator.page_size = settings.PAGE_SIZE
    
    leads = Lead.objects.all()
    result_page = paginator.paginate_queryset(leads, request)
    serializer = LeadAnalyticsSerializer(result_page, many=True)             #serializer for lead analytics
    return paginator.get_paginated_response(serializer.data)
  
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_lead(request, id):
    lead = get_object_or_404(Lead, pk=id)
    return Response(LeadSerializer(lead).data, status=status.HTTP_200_OK)


#TO DO: Plug In MailChimp
@api_view(['POST'])
@permission_classes([IsAuthenticated, IsAdminUser])
def invite_leads(request):
      lead_ids = request.data.get('lead_ids', None)
      if lead_ids:
        leads = get_list_or_404(Lead, id__in=lead_ids)
        invite_lead_to_onboard(leads)
        for lead in leads:
          lead.refresh_from_db()                    #refreshing the lead object to get the updated status
        
        paginator = PageNumberPagination()
        paginator.page_size = settings.PAGE_SIZE
        result_page = paginator.paginate_queryset(leads, request)
        serializer = LeadSerializer(result_page, many=True)
        if serializer.data:
          return paginator.get_paginated_response(serializer.data)
        else:
          return paginator.get_paginated_response(serializer.error)
      return Response({'error': 'No Leads Selected'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def create_lead(request):
    serializer = LeadSerializer(data=request.data)
    if serializer.is_valid():
      serializer.save()
      return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_422_UNPROCESSABLE_ENTITY)