from unittest.mock import patch
from django.utils import timezone
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from seamless.models import User, Profile, Plan, ProfilePlan
from rest_framework.authtoken.models import Token

class SignupPlanTests(APITestCase):
    '''
    Test cases for the signup_plan_by_profile API endpoint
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
        self.user1 = User.objects.create_user(username='testuser2', password='password1234', email='user2@example.com')
        self.user2 = User.objects.create_user(username='testuser3', password='password1234', email='user3@example.com')

        self.user3 = User.objects.create_user(username='testuser4', password='password1234', email='user4@example.com')

        self.profile = Profile.objects.create(user=self.user)
        # Create profiles for the users
        self.profile1 = Profile.objects.create(user=self.user1)
        self.profile2 = Profile.objects.create(user=self.user2)
        
        self.token = Token.objects.create(user=self.user)            # Create a token for the user
        self.client = APIClient()
        self.plan = Plan.objects.create(
            name='Test Plan',
            monthly_price=9.99,
            annual_discount_rate=0.20,
            annual_price=99.99,
            is_active=True
        )

        self.start_date = timezone.now()  # Get the current datetime with timezone
        self.renewal_date = self.start_date + timezone.timedelta(days=30)  # Start date + 30 days
        self.next_payment_date = self.start_date + timezone.timedelta(days=60)  # Start date + 60 days

        self.active_plan1 = ProfilePlan.objects.create(
            profile=self.profile,
            plan=self.plan,
            payment_terms='Monthly',  
            start_at=self.start_date,  
            renewal_at=self.renewal_date,  
            is_active=True,
            next_payment_at=self.next_payment_date 
        )
        self.new_active_plan1 = ProfilePlan.objects.create(
            profile=self.profile1,
            plan=self.plan,
            payment_terms='Monthly',  
            start_at=self.start_date,  
            renewal_at=self.renewal_date,  
            is_active=True,
            next_payment_at=self.next_payment_date 
        )

        self.active_plan2 = ProfilePlan.objects.create(
            profile=self.profile,
            plan=self.plan,
            payment_terms='Monthly',
            start_at=self.start_date, 
            renewal_at=self.renewal_date,
            is_active=True,
            next_payment_at=self.next_payment_date 
        )
      
      
        self.url = reverse('signup_plan_by_profile', args=[self.profile.id, self.plan.id])
        self.token_user1 = Token.objects.create(user=self.user1)
        self.token_user2 = Token.objects.create(user=self.user2)

    def test_signup_plan_success(self):
        '''
        Test case to check if the API endpoint is working correctly when the plan is successfully signed up for the user.
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        data = {
            'payment_terms': 'Monthly',
            'start_at': '2023-10-01',
            'renewal_at': '2024-10-01',
            'is_active': True,
            'next_payment_at': '2023-11-01'
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK) 
        self.assertIsNotNone(response.data)
        self.assertEqual(response.data['profile'], self.profile.id)  # Check the returned profile ID
        self.assertEqual(response.data['plan'], self.plan.id)  # Check the returned plan ID

    def test_signup_plan_profile_not_found(self):
        '''
        Test case to check if the API endpoint is working correctly when the profile is not found.
        '''
        url = reverse('signup_plan_by_profile', args=[999, self.plan.id])  # Non-existing profile ID
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        data = {
            'payment_terms': 'Monthly',
            'start_at': '2023-10-01',
            'renewal_at': '2024-10-01',
            'is_active': True,
            'next_payment_at': '2023-11-01'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_signup_plan_plan_not_found(self):
        '''
        Test case to check if the API endpoint is working correctly when the plan is not found.
        '''
        url = reverse('signup_plan_by_profile', args=[self.profile.id, 999])  # Non-existing plan ID
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        data = {
            'payment_terms': 'Monthly',
            'start_at': '2023-10-01',
            'renewal_at': '2024-10-01',
            'is_active': True,
            'next_payment_at': '2023-11-01'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_signup_plan_not_authenticated(self):
        '''
        Test case to check if the API endpoint is working correctly when the user is not authenticated.
        '''
        data = {
            'payment_terms': 'Monthly',
            'start_at': '2023-10-01',
            'renewal_at': '2024-10-01',
            'is_active': True,
            'next_payment_at': '2023-11-01'
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_signup_plan_missing_fields(self):
        '''
        Test case to check if the API returns a 422 response for missing required fields.
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        url = reverse('signup_plan_by_profile', args=[self.profile.id, self.plan.id])  
        missing_data = {
            "payment_terms": ""
        }
        response = self.client.post(url, missing_data)
        self.assertEqual(response.status_code, status.HTTP_422_UNPROCESSABLE_ENTITY)
          
    def test_cancel_plan_success(self):
        '''
        Test case to check if the API endpoint is working correctly when the plan is successfully cancelled for the user.
        '''
        url = reverse('cancel_plan_by_profile', args=[self.profile.id])  
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Check if the plans are set to inactive
        self.active_plan1.refresh_from_db()  # Refresh instance from the database
        self.active_plan2.refresh_from_db()  # Refresh instance from the database
        self.assertFalse(self.active_plan1.is_active)
        self.assertFalse(self.active_plan2.is_active)

    def test_cancel_plan_no_active_plans(self):
        '''
        Test case to check if the API endpoint is working correctly when the user has no active plans.
        '''
        self.active_plan1.is_active = False          # Make one of the plans inactive
        self.active_plan1.save()
        self.active_plan2.is_active = False
        self.active_plan2.save()

        url = reverse('cancel_plan_by_profile', args=[self.profile.id])
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        response = self.client.post(url)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "No active plan found")

    def test_cancel_plan_profile_not_found(self):
        '''
        Test case to check if the API endpoint is working correctly when the profile is not found.
        '''
        url = reverse('cancel_plan_by_profile', args=[999])  # Non-existing profile ID
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_cancel_plan_not_authenticated(self):
        '''
        Test case to check if the API endpoint is working correctly when the user is not authenticated.
        '''
        url = reverse('cancel_plan_by_profile', args=[self.profile.id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    @patch('seamless.views.profile_plan.ProfilePlan.save')
    def test_cancel_plan_exception_handling(self, mock_save):
        '''
        Test case to check if the API returns a 410 response when an exception occurs during cancellation.
        '''
        # Simulate an exception when saving the ProfilePlan
        mock_save.side_effect = Exception("Some error occurred")

        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))
        url = reverse('cancel_plan_by_profile', args=[self.profile.id])  # Adjust to your actual endpoint

        response = self.client.post(url)

        self.assertEqual(response.status_code, status.HTTP_410_GONE)  # Expecting 410 Gone
        self.assertEqual(response.data, {"error": "Unable to cancel plan"})  # Verify response data

    def test_get_active_plan_success(self):
        '''
        Test case to check if the API endpoint is working correctly when the user has an active plan.
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token_user1))  
        url = reverse('get_active_plan_by_profile', args=[self.profile1.id])  

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_get_active_plan_unauthorized_access(self):
        '''
        Test case to check if the API endpoint is working correctly when the user is not authorized to access the profile.
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token_user2))      # Client logged as user2 (not allowed to access user1's profile)
        url = reverse('get_active_plan_by_profile', args=[self.profile1.id])

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_get_active_plan_not_found(self):
        '''
        Test case to check if the API endpoint is working correctly when the profile does not exist.
        '''
        non_existent_profile_id = 999            # Using a non-existent profile ID 

        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token_user2))  # Use token for user2
        url = reverse('get_active_plan_by_profile', args=[non_existent_profile_id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)  # Expecting 404 for nonexistent profile

    def test_get_active_plan_profile_not_found(self):
        '''
        Test case to check if the API endpoint is working correctly when the profile is not found.
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token_user1))
        url = reverse('get_active_plan_by_profile', args=[999])  # Non-existing profile ID

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
      
    def test_get_active_plan_not_authenticated(self):
        '''
        Test case to check if the API endpoint is working correctly when the user is not authenticated.
        '''
        url = reverse('get_active_plan_by_profile', args=[self.profile1.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)              # Should return 401 Unauthorized

  
    def test_get_active_plan_success_with_no_plans(self):
        '''
        Test case to check when a user with an empty active plans list should return a 400 error.
        '''
        # Create a profile with no plans
        empty_profile = Profile.objects.create(user=self.user3)
        self.token = Token.objects.create(user=self.user3) 
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + str(self.token))  
        url = reverse('get_active_plan_by_profile', args=[empty_profile.id])

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)  # Expecting 400 for no active plan
        self.assertEqual(response.data, {"error": "No active plan found"})  