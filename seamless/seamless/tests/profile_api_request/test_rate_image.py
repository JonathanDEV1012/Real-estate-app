from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from django.urls import reverse
from seamless.models import User, Profile, APIRequestImages, ProfileAPIRequest, Image
from unittest.mock import patch
from rest_framework.authtoken.models import Token

class RateImageTestCase(TestCase):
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
        self.url = reverse('rate_api_image', args=[self.api_request_image.id])
    
    def test_rate_image_successful_rating(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        data={'rating': True}
        response = self.client.post(self.url, data, format='json')
        self.api_request_image.refresh_from_db()  # Reload from database
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(self.api_request_image.positive_rating)  # Ensure rating is updated
        self.assertEqual(response.data['positive_rating'], True)

    def test_rate_image_invalid_image_id(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        invalid_url = reverse('rate_api_image', args=[999])  
        data = {
            'rating': True
        }
        response = self.client.post(invalid_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)    
    
    def test_rate_image_invalid_rating_format(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        data={'rating': 'invalid_value'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)    