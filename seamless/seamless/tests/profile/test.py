import os
from unittest.mock import patch
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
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

        self.other_users = User.objects.create_user('otherusers', 'otherpassword')
        self.other_profile = Profile.objects.create(user=self.other_users)
        
        # Create an Image instance before creating profile images
        self.image = Image.objects.create(
            name='Test Image',
            url='http://example.com/test_image.jpg',
            size=2000,  # Example size in bytes
            width=800,
            height=600,
            is_public=True,
            rated_good=True,
            feedback_description='This is a good image.'
        )
        self.test_image = Image.objects.create(
            name='Test1 Image',
            url='http://example.com/test_image.jpg',
            size=2000,  # Example size in bytes
            width=800,
            height=600,
            is_public=True,
            rated_good=True,
            feedback_description='This is a good image.'
        )
        self.profile_image = ProfileImages.objects.create(profile=self.profile, image=self.test_image, active=True)
        # Create profile images using the created image instance
        for _ in range(15):  # Create 15 images associated with the same profile
            ProfileImages.objects.create(profile=self.profile, image=self.image, active=True)
        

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
        
    def test_get_profile_images_paginated_response(self):
        '''
        Test retrieving profile images with pagination
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))   
        url = reverse('get_profile_images', args=[self.profile.id])  
        response = self.client.get(url)
    
        self.assertEqual(response.status_code, 200)
        self.assertIn('count', response.data)
        self.assertIn('next', response.data)
        self.assertIn('previous', response.data)
        self.assertIn('results', response.data)
        self.assertEqual(response.data['count'], 16)       # Check that the count matches the number of created profile images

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

    def test_no_images_for_profile(self):
        '''
        Test response when no images exist for the profile
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))   
        ProfileImages.objects.filter(profile=self.profile).delete()            # Clear the images for the profile
        url = reverse('get_profile_images', args=[self.profile.id])  
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, 200)       # Check that we still get a response
        self.assertEqual(response.data['count'], 0)
        self.assertListEqual(response.data['results'], [])  # No results expected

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

    def test_create_profile_image_no_file(self):
        '''
        Test to ensure the API returns a 400 error when no image is provided.
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        url = reverse('create_profile_images', args=[self.profile.id])
        response = self.client.post(url, {}, format='multipart')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data, {"error": "No image provided"})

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

    def test_delete_profile_image_unauthorized_access(self):
        '''
        Test unauthorized access when attempting to delete another user's profile image.
        '''
       
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(Token.objects.create(user=self.other_users)))

        test_image = Image.objects.create(name='Test Image', url='test_image.jpg')
        url = reverse('delete_profile_image', args=[self.profile.id, test_image.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 401)

   