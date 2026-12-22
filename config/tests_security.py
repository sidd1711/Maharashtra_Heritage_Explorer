from django.contrib.auth.models import User
from django.core.cache import cache
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from config.validators import validate_image_file
from destinations.models import Destination, DestinationCategory, District, Region


class SecurityHardeningTests(TestCase):
    def setUp(self):
        cache.clear()
        self.region = Region.objects.create(name='Konkan')
        self.district = District.objects.create(name='Raigad', region=self.region)
        self.category = DestinationCategory.objects.create(name='Historical Forts')
        self.dest = Destination.objects.create(
            name='Raigad Fort',
            category=self.category,
            district=self.district,
            short_description='Capital fort.',
            historical_background='1674 coronation.',
            cultural_importance='Maratha heritage.',
            latitude=18.234700,
            longitude=73.446400,
        )
        self.user = User.objects.create_user('secuser', 'sec@example.com', 'StrongPass@2026')

    def test_security_headers_present(self):
        res = self.client.get(reverse('destinations:home'))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.headers.get('X-Frame-Options'), 'DENY')
        self.assertEqual(res.headers.get('X-Content-Type-Options'), 'nosniff')
        self.assertIn('Content-Security-Policy', res.headers)
        self.assertIn('Permissions-Policy', res.headers)

    def test_open_redirect_blocked_on_favorite_toggle(self):
        self.client.force_login(self.user)
        res = self.client.post(
            reverse('destinations:toggle_favorite', kwargs={'slug': self.dest.slug}),
            {'next': 'https://evil.example.com/phish'},
        )
        self.assertEqual(res.status_code, 302)
        self.assertEqual(res.headers['Location'], self.dest.get_absolute_url())

    def test_login_rate_limiting_after_five_failures(self):
        login_url = reverse('accounts:login')
        for _ in range(5):
            r = self.client.post(login_url, {'username': 'secuser', 'password': 'WrongPassword!'})
            self.assertEqual(r.status_code, 200)
        locked = self.client.post(login_url, {'username': 'secuser', 'password': 'WrongPassword!'})
        self.assertEqual(locked.status_code, 429)

    def test_fake_image_upload_rejected(self):
        fake = SimpleUploadedFile('payload.jpg', b'not-a-real-image-script', content_type='image/jpeg')
        with self.assertRaises(ValidationError):
            validate_image_file(fake)

        bad_ext = SimpleUploadedFile('script.svg', b'<svg></svg>', content_type='image/svg+xml')
        with self.assertRaises(ValidationError):
            validate_image_file(bad_ext)
