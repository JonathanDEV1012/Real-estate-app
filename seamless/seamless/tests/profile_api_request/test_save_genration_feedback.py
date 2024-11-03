from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from django.urls import reverse
from seamless.models import User, Profile, APIRequestImages, ProfileAPIRequest, Image
from unittest.mock import patch
from rest_framework.authtoken.models import Token

class SaveGenerationFeedbackTestCase(TestCase):
    def setUp(self):
        self.username = 'testuser1'
        self.password = 'password1234'
        self.email = 'testuser1@gmail.com'

        self.user = User.objects.create_user(
            username=self.username,
            password=self.password,
            email=self.email,
            is_staff=True,
        )
        self.profile = Profile.objects.create(user=self.user)
        self.profile_api_request = ProfileAPIRequest.objects.create(profile=self.profile, prompt="Test Prompt", type="image_type", credit_cost=1.00)
        self.image = Image.objects.create(name='Image 1', url='http://example.com/image1.jpg',
                                           size=150, width=200, height=300, is_public=True)
        self.api_request_image = APIRequestImages.objects.create(
            image=self.image,
            profile_api_request=self.profile_api_request,
            downloaded=False,
            positive_rating=False
        )

        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.url = reverse('feedback_api_image', args=[self.profile_api_request.id])


    def test_save_generation_feedback_successful(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token '+ str(self.token)) 
        data = {'feedback': 'This is a test feedback'}
        response = self.client.post(self.url, data, format='json')
        print("response", response)
        self.profile_api_request.refresh_from_db()    # Refresh from database to verify changes
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(self.profile_api_request.generation_feedback, 'This is a test feedback')
        self.assertEqual(response.data['generation_feedback'], 'This is a test feedback')

    def test_save_generation_feedback_invalid_image_id(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token '+ str(self.token)) 
        data = {'feedback': 'This is a test feedback'}
        url = reverse('feedback_api_image', args=[99999])
        response = self.client.post(url, data, format='json')        
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
    
    @patch('seamless.models.ProfileAPIRequest.save')
    def test_save_generation_feedback_invalid_feedback_type(self, mock_save):
        self.client.credentials(HTTP_AUTHORIZATION='Token '+ str(self.token)) 
        mock_save.side_effect = Exception("Database error")        
        data = {'feedback': 'Valid feedback'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)