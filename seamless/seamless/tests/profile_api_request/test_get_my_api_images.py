from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from django.urls import reverse
from seamless.models import User, Profile, APIRequestImages, ProfileAPIRequest, Image
from unittest.mock import patch
from rest_framework.authtoken.models import Token

class GetMyApiImagesTestCase(TestCase):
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
        self.url = reverse('my_api_images', args=[self.profile.id])

    def test_get_my_api_images_success(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        response = self.client.get(self.url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    
    def test_get_my_api_images_unauthorized(self):
        another_user = User.objects.create_user(
            username='anotheruser',
            password='password123',
            email='anotheruser@example.com'
        )
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(Token.objects.create(user=another_user)))        
        response = self.client.get(self.url)        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    