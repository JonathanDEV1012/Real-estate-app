import json
from django.test import TestCase
import datetime
import zoneinfo
from django.forms.models import model_to_dict
from seamless.serializers import ProfileImageSerializer
from seamless.models import Profile, User, Lead, Image, ProfileImages
class ProfileImageSerializerTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', email='test@test.com', password='testpassword')
        self.lead = Lead.objects.create(
             email='valid2@gmail.com', 
             name='Smith Doe',
             industry='Finance',
             title='Data Analyst',
             country='United States',
             company='Finance Corp',
         )
        self.profile = Profile.objects.create(
            user=self.user,
            lead=self.lead,
            is_active=True
        )
        self.image = Image.objects.create(name='Image 1', url='http://example.com/image1.jpg',
                                           size=150, width=200, height=300, is_public=True)
        self.profile_image = ProfileImages.objects.create(
            profile = self.profile,
            image = self.image
        )
        # Create some images associated with the profile
        self.image1 = Image.objects.create(name='Image 1', url='http://example.com/image1.jpg', 
                                            size=150, width=200, height=300, is_public=True)
        self.image2 = Image.objects.create(name='Image 2', url='http://example.com/image2.jpg', 
                                            size=250, width=400, height=600, is_public=False)
        self.profile_image1 = ProfileImages.objects.create(profile=self.profile, image=self.image1)
        self.profile_image2 = ProfileImages.objects.create(profile=self.profile, image=self.image2)
        self.profile.uploaded_images.add(self.profile_image1, self.profile_image2)

        # Create logins for the profile
        # ProfileLogins.objects.create(profile=self.profile, login_date='2021-01-01')  # Create a login record
       

    def test_valid_data(self):
            data = {
                'profile': {
                    'id': self.profile.id,
                    'user': model_to_dict(self.user),
                    'lead': model_to_dict(self.lead),              
                    'is_active': True,


                },  # Invalid since profile should not be None
                'image': {
                    'name': self.image.name,
                    'url': self.image.url,
                    'size': self.image.size,
                    'width': self.image.width,
                    'height': self.image.height,
                    'is_public': self.image.is_public,
                    'rated_good': 'True',
                    'feedback_description': 'Good image'
                },
                'active': True,
                # 'uploaded_date': '2021-01-01'
                # 'uploaded_date': datetime.strptime('2021-01-01', '%Y-%m-%d')
                'uploaded_date': datetime.datetime(2012, 11, 1, 8, 16, 13, tzinfo=zoneinfo.ZoneInfo(key='UTC'))

            }
            
            serializer = ProfileImageSerializer(data=data)
            # if not serializer.is_valid():
            #     print(serializer.data)
            #     print(serializer.errors)
            # else:
            self.assertTrue(serializer.is_valid())
            serialized_validated_data = ProfileImageSerializer(serializer.validated_data).data
            self.assertEqual(serialized_validated_data, serializer.data)
                