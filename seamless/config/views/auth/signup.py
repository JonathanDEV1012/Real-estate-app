from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from config.serializers import SignUpSerializer
from rest_framework.decorators import permission_classes
from rest_framework.permissions import AllowAny



@permission_classes([AllowAny])
class SignUpView(APIView):
    def post(self, request):
        serializer = SignUpSerializer(data=request.data)
        print("serializer"), serializer
        if serializer.is_valid():
            profile = serializer.save()
            print("profile"), profile
            return Response({
                'username': profile.user.username,
                'email': profile.user.email
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
