from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Destination, DestinationCategory, District, Favorite, Region


class DestinationModuleTests(TestCase):
    def setUp(self):
        self.region = Region.objects.create(name='Western Maharashtra')
        self.district = District.objects.create(name='Pune', region=self.region)
        self.category = DestinationCategory.objects.create(name='Historical Forts')
        self.dest = Destination.objects.create(
            name='Sinhagad Fort',
            category=self.category,
            district=self.district,
            short_description='Historic hill fort near Pune.',
            historical_background='Captured in 1670.',
            cultural_importance='Symbol of Maratha valor.',
            latitude=18.366300,
            longitude=73.755900,
            is_featured=True,
        )
        self.user = User.objects.create_user('explorer', 'e@example.com', 'Pass@12345')

    def test_home_page_loads(self):
        res = self.client.get(reverse('destinations:home'))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Discover the Soul of Maharashtra.')

    def test_destination_list_search_and_filter(self):
        res = self.client.get(reverse('destinations:list'), {'q': 'Sinhagad', 'category': self.category.slug})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Sinhagad Fort')

    def test_destination_detail_unavailable_fields(self):
        res = self.client.get(self.dest.get_absolute_url())
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Information not available')

    def test_toggle_favorite_requires_login_and_works(self):
        url = reverse('destinations:toggle_favorite', kwargs={'slug': self.dest.slug})
        res = self.client.post(url)
        self.assertEqual(res.status_code, 302)

        self.client.force_login(self.user)
        res = self.client.post(url)
        self.assertEqual(res.status_code, 302)
        self.assertTrue(Favorite.objects.filter(user=self.user, destination=self.dest).exists())

        self.client.post(url)
        self.assertFalse(Favorite.objects.filter(user=self.user, destination=self.dest).exists())

    def test_detail_renders_with_vercel_session_review_dict(self):
        self.client.force_login(self.user)
        session = self.client.session
        session['user_reviews'] = [{
            'destination_id': self.dest.id,
            'destination_name': self.dest.name,
            'destination_url': self.dest.get_absolute_url(),
            'rating': 5,
            'title': 'Great fort',
            'comment': 'Scenic trek.',
            'status': 'pending',
            'status_display': 'Pending Moderation',
        }]
        session.save()
        with self.settings(IS_VERCEL=True):
            res = self.client.get(self.dest.get_absolute_url())
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Great fort')
