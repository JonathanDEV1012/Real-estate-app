from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from django.conf import settings
from django.shortcuts import get_object_or_404

from seamless.models import ProfileAPIRequest, APIRequestImages, Profile
from seamless.serializers import APIRequestImageSerializer, ProfileAPIRequestSerializer
from seamless.utils.midjourney import interactions_post

@api_view(['POST'])
@permission_classes([IsAuthenticated,])
def generate_image(request):
    data = request.data
    prompt = data.get('prompt', None)
    type = data.get('type', None)
    if not prompt or not type:
       return Response(status=status.HTTP_400_BAD_REQUEST)
    try:
      profile = Profile.objects.get(user=request.user)
      generate_image_request_success = interactions_post(prompt)
      if not generate_image_request_success:
         return Response(status=status.HTTP_400_BAD_REQUEST)
      
      profile_request = ProfileAPIRequest.objects.create(
         profile=profile,
         prompt=prompt,
         type=type,
         credit_cost=1.00
      )
      
      return Response(ProfileAPIRequestSerializer(profile_request).data, status=status.HTTP_200_OK)
    except:
       return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated,])
def rate_image(request, id):
    api_image = get_object_or_404(APIRequestImages, pk=id)
    data = request.data
    try:
      if 'rating' in data:
          rating = data['rating']
          api_image.positive_rating = rating
          api_image.save()
          return Response(APIRequestImageSerializer(api_image).data, status=status.HTTP_200_OK)
    except:
       return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated,])
def download_image(request, id):
    api_image = get_object_or_404(APIRequestImages, pk=id)
    data = request.data
    try:
      if 'downloaded' in data:
          downloaded = data['downloaded']
          api_image.downloaded = downloaded
          api_image.save()
          return Response(APIRequestImageSerializer(api_image).data, status=status.HTTP_200_OK)
    except:
       return Response(status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
@permission_classes([IsAuthenticated,])
def save_generation_feedback(request, id):
    profile_request = get_object_or_404(ProfileAPIRequest, pk=id)
    data = request.data
    try:
      if 'feedback' in data:
          feedback = data['feedback']
          profile_request.generation_feedback = feedback
          profile_request.save()
          return Response(ProfileAPIRequestSerializer(profile_request).data, status=status.HTTP_200_OK)
    except:
       return Response(status=status.HTTP_400_BAD_REQUEST)




@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_my_api_images(request, id):
    profile = get_object_or_404(Profile, pk=id)
    if profile.user != request.user:
       return Response(status=status.HTTP_401_UNAUTHORIZED)
    
    results = APIRequestImages.objects.filter(profile_api_request__profile=profile).all()
    paginator = PageNumberPagination()
    paginator.page_size = settings.PAGE_SIZE
    result_page = paginator.paginate_queryset(results, request)

    serializer = APIRequestImageSerializer(result_page, many=True)
   #  if serializer.data:
    return paginator.get_paginated_response(serializer.data)
   #  else:
   #     return paginator.get_paginated_response(serializer.errors)



