from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from config.serializers.auth import PasswordResetConfirmSerializer
from django.contrib.auth import logout as auth_logout
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework.authtoken.models import Token

class LogoutView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Get the user's token
        token = Token.objects.get(user=request.user)
        token.delete()  # Deletes the token, effectively logging out the user
        return Response({"message": "Successfully logged out."}, status=status.HTTP_200_OK)