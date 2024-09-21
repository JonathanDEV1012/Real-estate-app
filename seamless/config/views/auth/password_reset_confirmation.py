from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from config.serializers.auth import PasswordResetConfirmSerializer

class PasswordResetConfirmView(APIView):
    def post(self, request, uidb64, token):
        data = {
            'uidb64': uidb64,
            'token': token,
            'new_password': request.data.get('new_password')
        }
        serializer = PasswordResetConfirmSerializer(data=data)

        if serializer.is_valid():
            serializer.save()  # This will update the user's password
            return Response({"message": "Password has been reset successfully."}, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)