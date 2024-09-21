from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import login
from config.serializers import SignInSerializer
from rest_framework.decorators import permission_classes
from rest_framework.permissions import AllowAny

from seamless.serializers import ProfileSerializer


# Requires CSRF tokens
@permission_classes([AllowAny])
class SignInView(APIView):
    def post(self, request):
        serializer = SignInSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.validated_data['user']
            token = serializer.validated_data['token']
            profile = serializer.validated_data['profile']

            # Log the user in
            login(request, user)

            profile_data = ProfileSerializer(profile).data

            return Response({
                'ok': True,
                'token': token,
                'profile': profile_data,
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)