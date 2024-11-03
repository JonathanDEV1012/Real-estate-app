from django.test import TestCase
from unittest.mock import patch, Mock
from django.conf import settings
from seamless.models import Lead, User, Profile, ProfileAPIRequest, Image, APIRequestImages
from seamless.utils.midjourney.api import save_image_to_profile

class TestSaveImageToProfile(TestCase):
    '''
    Test save_image_to_profile function
    '''
    def setUp(self):
        self.lead = Lead.objects.create(name="Test Lead")  
        self.user = User.objects.create(username="testuser", email="testuser@example.com")  
        self.profile = Profile.objects.create(
            user=self.user,
            lead=self.lead,
            available_credits=10,
            is_active=True,
            stripe_customer_id="cus_test123"
        )
        self.profile_api_request = ProfileAPIRequest.objects.create(
            profile=self.profile,
            prompt="Test prompt",
            type="test_type",
            credit_cost=10.00,
            generation_feedback="Good",
            message_id="test_message_id"
        )  
        self.image = Image.objects.create(
            name="Test Image",
            url="https://example.com/test_image.jpg",
            size=500,
            width=800,
            height=600,
            is_public=True,
            rated_good=None,
            feedback_description=None
        )  # Create an Image instance
        self.msg_id = self.profile_api_request.message_id  # Use the message_id from the ProfileAPIRequest

    @patch('seamless.models.APIRequestImages.objects.get')
    def test_save_image_profile_success(self, mock_get):
        '''
        Test the save_image_to_profile function when the API returns a 200 status code
        '''
        mock_get.return_value = self.profile_api_request
        result = save_image_to_profile(self.image, self.msg_id)
        mock_get.assert_called_once_with(message_id=self.msg_id)
        self.assertTrue(result)

        saved_image = APIRequestImages.objects.filter(
            profile_api_request=self.profile_api_request,
            image=self.image
        ).first()
        self.assertIsNotNone(saved_image)

    @patch('seamless.models.APIRequestImages.objects.get')
    def test_save_image_profile_failure(self, mock_get):
        '''
        Test the save_image_to_profile function when the API returns a 200 status code
        '''
        mock_get.side_effect = APIRequestImages.DoesNotExist
        result = save_image_to_profile(self.image, self.msg_id)

        mock_get.assert_called_once_with(message_id=self.msg_id)

        # Verify that the function returns False on failure
        self.assertFalse(result)

    