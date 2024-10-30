from django.test import TestCase
from rest_framework.exceptions import ValidationError
from seamless.models import User, Profile, Image, ProfileImages, Plan, ProfilePlan, Lead, ProfileLogins
from seamless.serializers import ProfileAnalyticsSerializer, ProfileImageSerializer
from django.utils import timezone
from django.forms.models import model_to_dict
from datetime import datetime

class ProfileAnalyticsSerializerTests(TestCase):
    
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


        self.active_plan = ProfilePlan.objects.create(
            profile=self.profile,
            plan=self.plan,
            payment_terms='Monthly',  
            start_at=self.start_date,  
            renewal_at=self.renewal_date,  
            is_active=True,
            next_payment_at=self.next_payment_date 
        )

    def test_num_images(self):
        """
        Test that the number of images is calculated correctly.
        """
        serializer = ProfileAnalyticsSerializer(instance=self.profile)
        self.assertEqual(serializer.data['num_images'], 3)

    def test_num_logins(self):
        """
        Test that the number of logins is calculated correctly.
        """
        ProfileLogins.objects.create(profile=self.profile, login_date='2021-02-01')  # Create a login record
        serializer = ProfileAnalyticsSerializer(instance=self.profile)
        self.assertEqual(serializer.data['num_logins'], 1)

    def test_has_active_plan_false(self):
        """
        Test that has_active_plan returns False if there is no active plan.
        """
        # Remove the active plan to test the negative case
        self.active_plan.is_active = False
        self.active_plan.save()
        
        serializer = ProfileAnalyticsSerializer(instance=self.profile)
        self.assertFalse(serializer.data['has_active_plan'])

    