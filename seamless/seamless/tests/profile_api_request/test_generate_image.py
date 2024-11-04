from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from unittest.mock import patch, Mock, MagicMock
from seamless.models import User, Profile, ProfileAPIRequest  # Ensure actual model imports


class GenerateImageTests(APITestCase):
    def setUp(self):
        # Setup test user, profile, and token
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
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.url = reverse('generate_api_image')  # Replace with actual URL name

    @patch('seamless.views.profile_api_request.interactions_post')
    def test_generate_image_success(self, mock_interaction_post):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))

        
        mock_interaction_post_data = True
        
        mock_interaction_post.return_value = mock_interaction_post_data
        data = {
            'prompt': 'A beautiful sunset over the mountains',
            'type': 'landscape'
        }
        
        # Send the POST request to the generate_image endpoint
        response = self.client.post(self.url, data, format='json')
        print("response", response)
        # Assertions
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_missing_data_failure(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        data = {

        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    @patch('seamless.views.profile_api_request.interactions_post')
    def test_generate_image_failure(self, mock_interaction_post):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        mock_interaction_post_data = False
        mock_interaction_post.return_value = mock_interaction_post_data
        data = {
            'prompt': 'A beautiful sunset over the mountains',
            'type': 'landscape'
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        mock_interaction_post.assert_called_once()

    @patch('seamless.views.profile_api_request.Profile.objects.get')
    @patch('seamless.views.profile_api_request.interactions_post')
    @patch('seamless.views.profile_api_request.ProfileAPIRequest.objects.create')
    def test_profile_api_request_creation_exception(self, mock_profile_api_request_create, mock_interactions_post, mock_profile_get):
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        mock_profile_get.return_value = MagicMock()
        mock_interactions_post.return_value = True
        mock_profile_api_request_create.side_effect = Exception("An error occurred")
        data = {
            "prompt": "A beautiful sunset over the mountains",
            "type": "landscape"
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        