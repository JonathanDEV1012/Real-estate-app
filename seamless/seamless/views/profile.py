from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from django.conf import settings
from django.shortcuts import get_object_or_404

from seamless.models import Profile, ProfileImages, Image
from seamless.serializers import (
  ProfileSerializer, 
  ProfileAnalyticsSerializer,
  ProfileImageSerializer
)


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
        image = request.FILES['image']
        try:
            name = image.name
            img = Image.objects.create(
              name=name,
              image=image,
            )

            profile_image = ProfileImages.objects.create(
              profile=profile,
              image=img,
            )
            return Response(ProfileImageSerializer(profile_image).data, status=status.HTTP_200_OK)
        except:
            return Response({"error": "Cannot create profile image"}, status=status.HTTP_400_BAD_REQUEST)
        


# Check for hard vs soft delete
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_profile_image(request, id, image_id):
    profile = get_object_or_404(Profile, pk=id)
    if profile.user != request.user:
       return Response(status=status.HTTP_401_UNAUTHORIZED)
    
    image = get_object_or_404(Image, image_id)
    try:
      profile_image = ProfileImages.objects.get(profile=profile, image=image)
      profile_image.active = False
      profile_image.save()
      return Response(status=status.HTTP_204_NO_CONTENT)
    except:
       return Response({"error": "Cannot delete profile image"}, status=status.HTTP_400_BAD_REQUEST)