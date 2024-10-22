from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status
import logging
from seamless.utils.s3 import upload_to_s3
from django.conf import settings
from django.shortcuts import get_object_or_404

from seamless.models import Profile, ProfileImages, Image
from seamless.serializers import (
  ProfileSerializer, 
  ProfileAnalyticsSerializer,
  ProfileImageSerializer
)

logger = logging.getLogger(__name__)

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdminUser])
def get_profiles(request):
    paginator = PageNumberPagination()
    paginator.page_size = settings.PAGE_SIZE
    
    profiles = Profile.objects.all()
    result_page = paginator.paginate_queryset(profiles, request)
    serializer = ProfileAnalyticsSerializer(result_page, many=True)
    if serializer.data:
      return paginator.get_paginated_response(serializer.data)
    else:
       return paginator.get_paginated_response(serializer.error)
    


@api_view(['GET'])
@permission_classes([IsAuthenticated, ])
def get_profile(request, id):
    profile = get_object_or_404(Profile, pk=id)
    return Response(ProfileSerializer(profile).data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated, ])
def get_profile_images(request, id):
    profile = get_object_or_404(Profile, pk=id)
    if profile.user != request.user:
       return Response(status=status.HTTP_401_UNAUTHORIZED)
    
    paginator = PageNumberPagination()
    paginator.page_size = settings.PAGE_SIZE
    
    results = ProfileImages.objects.filter(profile=profile)
    result_page = paginator.paginate_queryset(results, request)
    serializer = ProfileImageSerializer(result_page, many=True)
    if serializer.data:
      return paginator.get_paginated_response(serializer.data)
    else:
       return paginator.get_paginated_response(serializer.error)
    


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_profile_image(request, id):
    profile = get_object_or_404(Profile, pk=id)
    if 'image' in request.FILES:
        image_url = request.FILES['image']
        try:
            file_content = image_url.read()
            file_name = image_url.name.split('.')[0]
            file_extension = image_url.name.split('.')[-1]

            s3_url = upload_to_s3(file_content, file_name, file_extension)
            name = image_url.name
            img = Image.objects.create(
              name=name,
              url=s3_url,                        #remove image=image, no field name 'image' in Image Model
            )

            profile_image = ProfileImages.objects.create(
              profile=profile,
              image=img,
            )
            return Response(ProfileImageSerializer(profile_image).data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.error(f"Error creating profile image: {e}")
            return Response({"error": "Cannot create profile image"}, status=status.HTTP_400_BAD_REQUEST)
    else:
        return Response({"error": "No image provided"}, status=status.HTTP_400_BAD_REQUEST)    
        


# Check for hard vs soft delete
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_profile_image(request, id, image_id):
    profile = get_object_or_404(Profile, pk=id)
    if profile.user != request.user:
       return Response(status=status.HTTP_401_UNAUTHORIZED)
    
    image = get_object_or_404(Image, pk=image_id)
    try:
      profile_image = ProfileImages.objects.get(profile=profile, image=image)
      profile_image.active = False
      profile_image.save()
      return Response({"message":"Profile Image is deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    except Exception as e:
       logger.error(f"Error creating profile image: {e}")
       return Response({"error": "Cannot delete profile image"}, status=status.HTTP_400_BAD_REQUEST)