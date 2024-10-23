from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APITestCase
from seamless.models import Lead
from seamless.models.user import User
from rest_framework.authtoken.models import Token

class LeadTests(APITestCase):

    def setUp(self):
        '''
        Test Class for the Lead API
        '''
        self.url = reverse("create_lead") 
        self.valid_payload = {
            "email": "john@example.com",
            "name": "John Doe",
            "industry": "Technology",
            "title": "Software Engineer",
            "country": "United States",
            "company": "Tech Innovations Inc."
        }
        self.invalid_payload = {
            "email": "invalid-email",
            "name": "",
            "industry": "Technology",
            "title": "Software Engineer",
            "country": "United States",
            "company": "Tech Innovations Inc."
        }

        self.client = APIClient()
        self.admin_user = User.objects.create_superuser(username='admin', password='password')
        self.token = Token.objects.create(user=self.admin_user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

       

    def test_create_lead_valid(self):
        '''
        Test that creating a lead with valid data returns 200 and creates a lead
        '''
        response = self.client.post(self.url, self.valid_payload)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Lead.objects.count(), 1)
        self.assertEqual(Lead.objects.get().email, self.valid_payload['email'])

    def test_create_lead_invalid(self):
        '''
        Test that creating a lead with invalid data returns 422 and does not create a lead
        '''
        response = self.client.post(self.url, self.invalid_payload)
        self.assertEqual(response.status_code, status.HTTP_422_UNPROCESSABLE_ENTITY)
        self.assertEqual(Lead.objects.count(), 0)  # Ensure no leads were created



    def test_invite_leads_success(self):
        '''
        Test that inviting leads returns 200 and creates invitations
        '''
        lead_response = self.client.post(self.url, self.valid_payload)
        self.assertEqual(lead_response.status_code, status.HTTP_200_OK)
        lead_id = Lead.objects.get(email=self.valid_payload['email']).id
        url = reverse('invite_leads')  
        data = {
            'lead_ids': [lead_id],
        }

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)

    def test_invite_leads_no_ids(self):
        '''
        Test that inviting leads with no IDs returns 400
        '''
        url = reverse('invite_leads')
        data = {
            'lead_ids': [],
        }

        response = self.client.post(url, data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST


    def test_invite_leads_not_authenticated(self):
        '''
        Test that unauthenticated user cannot invite leads
        '''
        lead_response = self.client.post(self.url, self.valid_payload)
        self.assertEqual(lead_response.status_code, status.HTTP_200_OK)
        lead_id = Lead.objects.get(email=self.valid_payload['email']).id       
        self.client.credentials()
        url = reverse('invite_leads')
        data = {
            'lead_ids': [lead_id],
        }

        response = self.client.post(url, data)
        self.assertEqual(response.status_code,status.HTTP_401_UNAUTHORIZED)
        
    def test_invite_leads_not_authorized(self):
        '''
        Test that non-admin user cannot invite leads
        '''
        normal_user = User.objects.create_user(username='user', password='password')      # Create a non-admin user
        token = Token.objects.create(user=normal_user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        lead_response = self.client.post(self.url, self.valid_payload)
        self.assertEqual(lead_response.status_code, status.HTTP_200_OK)
        lead_id = Lead.objects.get(email=self.valid_payload['email']).id
        url = reverse('invite_leads')
        data = {
            'lead_ids': [lead_id],
        }

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN) # Forbidden for non-admin users

    def test_invite_leads_invalid_id(self):
        '''
        Test that inviting a lead with an invalid ID returns 404
        '''
        url = reverse('invite_leads')
        data = {
            'lead_ids': [999],  # Assuming 999 is an invalid ID
        }

        response = self.client.post(url, data)
        self.assertEqual(response.status_code,status.HTTP_404_NOT_FOUND)  # Ensure it handles not found

    def test_get_lead_success(self):
        '''
        Test that retrieving a lead by ID returns the correct lead
        '''
        lead_response = self.client.post(self.url, self.valid_payload)
        self.assertEqual(lead_response.status_code, status.HTTP_200_OK)
        lead_id = Lead.objects.get(email=self.valid_payload['email']).id
        url = reverse("get_lead_by_id", args=[lead_id]) 
        response = self.client.get(url)                                   # Retrieve the lead by ID
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['email'], self.valid_payload['email']) 
        self.assertEqual(response.data['name'], self.valid_payload['name'])   

    def test_get_lead_not_found(self):
        '''
        Test that retrieving a lead that does not exist returns 404
        '''
        url = reverse("get_lead_by_id", args=[999])  # Assume 999 is an ID that does not exist
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_get_lead_unauthenticated(self):
        '''
        Test that unauthenticated user cannot retrieve lead
        '''
        self.client.credentials()  # Ensure client is unauthorized
        lead_response = self.client.post(self.url, self.valid_payload)
        self.assertEqual(lead_response.status_code, status.HTTP_200_OK)
        lead_id = Lead.objects.get(email=self.valid_payload['email']).id
        url = reverse("get_lead_by_id", args=[lead_id]) 
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_leads_as_admin_user(self):
        '''
        Test that admin user can retrieve leads
        '''
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        lead_response = self.client.post(self.url, self.valid_payload)      # Create a lead
        self.assertEqual(lead_response.status_code, status.HTTP_200_OK)
        url = reverse("get_all_leads")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1) 
    
    def test_get_leads_as_normal_user(self):
        '''
        Test that normal user cannot retrieve leads
        '''
        self.normal_user = User.objects.create_user(username='normal_user', password='password')    #User without admin privileges
        token = Token.objects.create(user=self.normal_user)    #Create token for normal user
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        url = reverse("get_all_leads")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_get_leads_without_authentication(self):
        '''
        Test that unauthenticated user cannot retrieve leads
        '''
        self.client.credentials()
        url = reverse("get_all_leads")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

