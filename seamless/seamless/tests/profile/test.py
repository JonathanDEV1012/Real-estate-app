import os
from django.urls import reverse
from rest_framework.test import APIClient, APITestCase
from rest_framework import status
from seamless.models import User
from seamless.models import Profile, ProfileImages, Image
from rest_framework.authtoken.models import Token
class ProfileTest(APITestCase):
    '''
    Test class for the Profile API
    '''
    def setUp(self):
        self.username = 'testuser1'
        self.password = 'password1234'
        self.email = 'testuser1@example.com'

        self.user = User.objects.create_user(
            username=self.username,
            password=self.password,
            email=self.email,
            is_staff=True,
        )
        self.profile = Profile.objects.create(user=self.user)
        self.token = Token.objects.create(user=self.user)            # Create a token for the user
        self.client = APIClient()
        self.url = reverse('get_all_profiles')

    def test_get_all_profiles_as_admin(self):
        '''
        Test to get all profiles as an admin user
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))          # Authenticate the user
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_unauthenticated_get_profiles(self):
        '''
        Test to get all profiles without authentication
        '''
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)           

    def test_get_single_profile(self):
        '''
        Test to get a single profile as an admin user
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))          # Authenticate the user
        url = reverse('get_profile', args=[self.profile.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_unauthorized_profile_access(self):
        '''
        Test to get a single profile without authentication
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        other_user = User.objects.create_user(username='otheruser', password='otherpassword')
        other_profile = Profile.objects.create(user=other_user)
        url = reverse('get_profile_images', args=[other_profile.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_profile_image(self):
        '''
        Test to create a profile image as an admin user
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        url = reverse('create_profile_images', args=[self.profile.id])
        fake_image_path = 'test_image.jpg'
        with open(fake_image_path, 'wb') as img:
            img.write(b'test image content')  # Create a fake image for testing
        with open(fake_image_path, 'rb') as img:
            response = self.client.post(url, {'image': img}, format='multipart')
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            self.assertIn('image', response.data)  # Check if 'image' key exists 
            self.assertIn('url', response.data['image'])  # Check if 'url' key exists within 'image'
            self.assertIsNotNone(response.data['image']['url'])

        if os.path.exists(fake_image_path):   # Clean up the temporary test image file
            os.remove(fake_image_path)

    def test_delete_profile_image(self):
        '''
        Test to delete a profile image as an admin user
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        test_image = Image.objects.create(name='Test Image', url='test_image.jpg')
        profile_image = ProfileImages.objects.create(profile=self.profile, image=test_image)
        url = reverse('delete_profile_image', args=[self.profile.id, test_image.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        profile_image.refresh_from_db()     # Reload the profile_image to check if it's marked as inactive
        self.assertFalse(profile_image.active)  # Check if the active field is False

    def test_unauthorized_delete_profile_image(self):
        '''
        Test to delete without authentication
        '''
        self.client.login(username='new_user', password='securepassword123')
        other_user = User.objects.create_user(username='otheruser', password='otherpassword')
        other_profile = Profile.objects.create(user=other_user)
        image = Image.objects.create(name='Other Image')
        profile_image = ProfileImages.objects.create(profile=other_profile, image=image)
        url = reverse('delete_profile_image', args=[other_profile.id, image.pk])
        response = self.client.delete(url)    # Try to delete the image as a non-admin user
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertTrue(ProfileImages.objects.filter(pk=profile_image.id).exists())   #profile_image still exists and is active
        profile_image.refresh_from_db()      #Refresh the profile_image from the database to ensure it's the latest state
        self.assertTrue(profile_image.active)    #Check that the active field is still True