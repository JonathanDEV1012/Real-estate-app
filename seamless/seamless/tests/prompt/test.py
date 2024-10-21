from django.urls import reverse
from seamless.models import User
from rest_framework.test import APIClient, APITestCase
from rest_framework import status
from seamless.models import Prompt
from rest_framework.authtoken.models import Token

class PromptsTest(APITestCase):

  def setUp(self):

    self.username = 'new_user'
    self.password = 'securepassword123'
    self.email = 'new_user@example.com'

    self.user = User.objects.create_user(
        username=self.username,
        password=self.password,
        email=self.email
    )
    self.token = Token.objects.create(user=self.user)
    self.client = APIClient()
    self.url = reverse('get_prompts')

    self.client.login(username='new_user', password='securepassword123')
    # import pdb; pdb.set_trace()
    for i in range(5):
        Prompt.objects.create(
            style=f'Style {i}',
            object=f'Object {i}',
            prompt=f'Prompt text {i}',
            is_active=True,
            is_test=False,
            order=i
        )
    self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
  
  def test_get_all_prompts(self):
      response = self.client.get(self.url)
    #   import pdb; pdb.set_trace()
      self.assertEqual(response.status_code, status.HTTP_200_OK)
      self.assertEqual(len(response.data['results']), 5)

  
  def test_pagination(self):
      with self.settings(PAGE_SIZE=2):
          response = self.client.get(self.url)
          self.assertEqual(response.status_code, status.HTTP_200_OK)
          self.assertEqual(len(response.data['results']), 2)
          self.assertIsNotNone(response.data['next'])
  
 
  def test_unauthenticated_access(self):
      self.client.logout()
      response = self.client.get(self.url)
      self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)