# from django.urls import reverse
# from django.contrib.auth import get_user_model
# from rest_framework.test import APIClient, APITestCase
# from rest_framework import status
# from django.contrib.auth.models import User
# from seamless.models import Prompt

# class PromptsTest(APITestCase):

#   def setUp(self):
#     User = get_user_model()  #
#     self.user = User.objects.create_user(
#     username="testuser",
#     password='testpassword'
#     )
#     self.client = APIClient()
    
#     self.client.login(username='testuser', password='testpassword')
#     # import pdb; pdb.set_trace()
#     for i in range(5):
#         Prompt.objects.create(title=f'Prompt {i}')
#     self.url = reverse('get_prompts')

  
#   def test_get_all_prompts(self):
#       response = self.client.get(self.url)
#       import pdb; pdb.set_trace()
#       self.assertEqual(response.status_code, status.HTTP_200_OK)
#       self.assertEqual(len(response.data['results']), 5)

  
#   def test_pagination(self):
#       with self.settings(PAGE_SIZE=2):
#           response = self.client.get(self.url)
#           self.assertEqual(response.status_code, status.HTTP_200_OK)
#           self.assertEqual(len(response.data['results']), 2)
#           self.assertIsNotNone(response.data['next'])
  
 
#   def test_unauthenticated_access(self):
#       self.client.logout()
#       response = self.client.get(self.url)
#       self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)