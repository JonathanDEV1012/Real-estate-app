from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from seamless.models import Plan  


class PlanAPITests(APITestCase):
    def setUp(self):

        self.plan1 = Plan.objects.create(
            name="Basic Plan",
            description="This is a basic plan offering essential features.",
            monthly_price=10.00,
            annual_price=100.00,
            annual_discount_rate=0.20,
            features=["Feature 1", "Feature 2"]
        )
        self.plan2 = Plan.objects.create(
            name="Premium Plan",
            description="This is a premium plan with additional benefits.",
            monthly_price=25.00,
            annual_price=250.00,
            annual_discount_rate=0.15,
            features=["Feature A", "Feature B", "Feature C"]
        )

        self.plan = Plan.objects.create(
            name="Basic Plan",
            description="This is a basic plan offering essential features.",
            monthly_price=10.00,
            annual_price=100.00,
            annual_discount_rate=0.20,
            features=["Feature 1", "Feature 2"]
        )
    def test_get_all_plans(self):
        '''
        Test the /plans/ endpoint returns a list of plans
        '''
        url = reverse('get_all_plans')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('count', response.data)
        self.assertIn('next', response.data)
        self.assertIn('previous', response.data)
        self.assertIn('results', response.data)
        self.assertEqual(response.data['count'], 3)    # Check that the response contains the correct number of plans

        first_plan = response.data['results'][0]
        self.assertEqual(first_plan['name'], "Basic Plan")
        self.assertEqual(first_plan['monthly_price'], "10.00")
        self.assertEqual(first_plan['annual_price'], "100.00")
        self.assertEqual(first_plan['annual_discount_rate'], "0.20")
        self.assertEqual(first_plan['features'], ["Feature 1", "Feature 2"])

    def test_get_all_plans_empty(self):
        '''
        Test the /plans/ endpoint returns an empty list when there are no plans
        '''
        Plan.objects.all().delete()  # Remove all plans

        url = reverse('get_all_plans')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 0)
        self.assertEqual(response.data['results'], [])

    def test_get_plan_success(self):
        '''
        Test the /plans/<id>/ endpoint returns the correct plan
        '''
        url = reverse('get_plan', args=[self.plan.id])  # Use the URL with the plan ID
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], "Basic Plan")
        self.assertEqual(response.data['monthly_price'], "10.00")
        self.assertEqual(response.data['annual_price'], "100.00")
        self.assertEqual(response.data['annual_discount_rate'], "0.20")
        self.assertEqual(response.data['features'], ["Feature 1", "Feature 2"])

