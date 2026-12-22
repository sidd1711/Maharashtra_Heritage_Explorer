from django.test import TestCase
from django.urls import reverse
from destinations.models import Destination, DestinationCategory, District, Region


class TourismMapTests(TestCase):
    def setUp(self):
        reg = Region.objects.create(name='Konkan')
        dist = District.objects.create(name='Mumbai', region=reg)
        cat = DestinationCategory.objects.create(name='Ancient Caves')
        Destination.objects.create(
            name='Elephanta Caves',
            category=cat,
            district=dist,
            short_description='Island caves.',
            historical_background='5th century CE.',
            cultural_importance='Trimurti sculpture.',
            latitude=18.963300,
            longitude=72.931500,
        )

    def test_map_api_returns_json(self):
        res = self.client.get(reverse('tourism_map:api_destinations'))
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(len(data['destinations']), 1)
        self.assertEqual(data['destinations'][0]['name'], 'Elephanta Caves')
