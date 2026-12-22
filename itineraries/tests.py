import json
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from destinations.models import Destination, DestinationCategory, District, Region
from .models import TravelItinerary, haversine_km


class ItineraryModuleTests(TestCase):
    def setUp(self):
        reg = Region.objects.create(name='Konkan')
        dist = District.objects.create(name='Raigad', region=reg)
        cat = DestinationCategory.objects.create(name='Historical Forts')
        self.d1 = Destination.objects.create(
            name='Raigad Fort',
            category=cat,
            district=dist,
            short_description='Capital of Maratha Empire.',
            historical_background='Coronation in 1674.',
            cultural_importance='Heritage fort.',
            latitude=18.234700,
            longitude=73.446400,
        )
        self.user = User.objects.create_user('planner', 'p@example.com', 'Pass@12345')

    def test_haversine_positive(self):
        dist_km = haversine_km(18.5204, 73.8567, 19.0760, 72.8777)
        self.assertGreater(dist_km, 100)
        self.assertLess(dist_km, 150)

    def test_authenticated_user_can_save_itinerary(self):
        self.client.force_login(self.user)
        payload = json.dumps([{'destination_id': self.d1.id, 'day': 1, 'notes': 'Morning'}])
        res = self.client.post(
            reverse('itineraries:planner'),
            {'title': 'Konkan Trip', 'duration_days': 2, 'description': 'Test', 'stops_json': payload},
        )
        self.assertEqual(res.status_code, 302)
        it = TravelItinerary.objects.get(title='Konkan Trip')
        self.assertEqual(it.total_stops(), 1)

    def test_planner_preloads_destination_from_add_query(self):
        res = self.client.get(reverse('itineraries:planner') + f'?add={self.d1.id}')
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Raigad Fort')
        self.assertContains(res, f'"destination_id": {self.d1.id}')
