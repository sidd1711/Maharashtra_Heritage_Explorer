from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class DashboardAccessTests(TestCase):
    def setUp(self):
        self.regular = User.objects.create_user('regular', 'reg@example.com', 'Pass@12345')
        self.staff = User.objects.create_user('staffadmin', 's@example.com', 'Pass@12345', is_staff=True)

    def test_non_staff_cannot_access_dashboard(self):
        self.client.force_login(self.regular)
        res = self.client.get(reverse('dashboard:overview'))
        self.assertEqual(res.status_code, 403)

    def test_staff_can_access_dashboard(self):
        self.client.force_login(self.staff)
        res = self.client.get(reverse('dashboard:overview'))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Administration Overview')
