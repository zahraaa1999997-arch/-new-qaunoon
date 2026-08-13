from django.test import TestCase
from django.urls import reverse


class WebRouteTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_plan_listing_page_loads(self):
        response = self.client.get(reverse('plan_list_web'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'subscriptions/plan_list.html')
