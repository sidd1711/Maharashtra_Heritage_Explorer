from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from destinations.models import Destination, DestinationCategory, District, Region
from .models import DestinationReview


class ReviewModuleTests(TestCase):
    def setUp(self):
        reg = Region.objects.create(name='Marathwada')
        dist = District.objects.create(name='Chhatrapati Sambhajinagar', region=reg)
        cat = DestinationCategory.objects.create(name='Ancient Caves')
        self.dest = Destination.objects.create(
            name='Ellora Caves',
            category=cat,
            district=dist,
            short_description='UNESCO rock-cut caves.',
            historical_background='6th-10th century CE.',
            cultural_importance='Kailasa Temple.',
            latitude=20.026800,
            longitude=75.177100,
        )
        self.user = User.objects.create_user('revuser', 'r@example.com', 'Pass@12345')

    def test_submit_review_defaults_to_pending(self):
        self.client.force_login(self.user)
        res = self.client.post(
            reverse('reviews:submit', kwargs={'slug': self.dest.slug}),
            {'rating': 5, 'title': 'Magnificent', 'comment': 'Must-visit heritage site.'},
        )
        self.assertEqual(res.status_code, 302)
        review = DestinationReview.objects.get(user=self.user, destination=self.dest)
        self.assertEqual(review.status, 'pending')
