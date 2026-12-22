
from django.test import TestCase
from django.urls import reverse


class DashboardTest(TestCase):

    def test_dashboard_status_code(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_contains_title(self):
        response = self.client.get(reverse('dashboard'))
        self.assertContains(response, 'RBAC Management System')

