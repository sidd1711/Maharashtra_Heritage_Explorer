from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountsModuleTests(TestCase):
    def test_register_creates_user_and_profile(self):
        res = self.client.post(
            reverse('accounts:register'),
            {
                'username': 'newexplorer',
                'email': 'new@example.com',
                'first_name': 'Aarav',
                'last_name': 'Patil',
                'password1': 'StrongPass@2026',
                'password2': 'StrongPass@2026',
            },
        )
        self.assertEqual(res.status_code, 302)
        user = User.objects.get(username='newexplorer')
        self.assertTrue(hasattr(user, 'profile'))

    def test_profile_requires_login(self):
        res = self.client.get(reverse('accounts:profile'))
        self.assertEqual(res.status_code, 302)
