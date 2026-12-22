import math
from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse
from destinations.models import Destination


def haversine_km(lat1, lon1, lat2, lon2):
    """Calculate approximate straight-line distance in km between two coordinates."""
    r = 6371.0
    phi1, phi2 = math.radians(float(lat1)), math.radians(float(lat2))
    d_phi = math.radians(float(lat2) - float(lat1))
    d_lambda = math.radians(float(lon2) - float(lon1))
    a = (
        math.sin(d_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return round(r * c, 1)


class TravelItinerary(models.Model):
    """User-created multi-day Maharashtra travel itinerary."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='itineraries')
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    duration_days = models.PositiveSmallIntegerField(default=1)
    start_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Travel Itineraries'
        ordering = ['-updated_at']

    def get_absolute_url(self):
        return reverse('itineraries:detail', kwargs={'pk': self.pk})

    def total_stops(self):
        return ItineraryStop.objects.filter(day__itinerary=self).count()

    def estimated_entry_cost_inr(self):
        stops = ItineraryStop.objects.filter(day__itinerary=self).select_related('destination')
        costs = [
            s.destination.estimated_cost_inr
            for s in stops
            if s.destination.estimated_cost_inr is not None
        ]
        return sum(costs) if costs else None

    def approximate_total_distance_km(self):
        stops = list(
            ItineraryStop.objects.filter(day__itinerary=self)
            .select_related('destination')
            .order_by('day__day_number', 'stop_order')
        )
        if len(stops) < 2:
            return 0.0
        total = 0.0
        for i in range(len(stops) - 1):
            d1 = stops[i].destination
            d2 = stops[i + 1].destination
            total += haversine_km(d1.latitude, d1.longitude, d2.latitude, d2.longitude)
        return round(total, 1)

    def __str__(self):
        return f"{self.title} ({self.user.username})"


class ItineraryDay(models.Model):
    """Single day within a TravelItinerary."""

    itinerary = models.ForeignKey(
        TravelItinerary, on_delete=models.CASCADE, related_name='days'
    )
    day_number = models.PositiveSmallIntegerField()
    title = models.CharField(max_length=150, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['day_number']
        constraints = [
            models.UniqueConstraint(
                fields=['itinerary', 'day_number'], name='unique_itinerary_day_number'
            )
        ]

    def __str__(self):
        return f"{self.itinerary.title} - Day {self.day_number}"


class ItineraryStop(models.Model):
    """Ordered destination stop within an ItineraryDay."""

    day = models.ForeignKey(ItineraryDay, on_delete=models.CASCADE, related_name='stops')
    destination = models.ForeignKey(
        Destination, on_delete=models.CASCADE, related_name='itinerary_stops'
    )
    stop_order = models.PositiveSmallIntegerField(default=1)
    notes = models.CharField(max_length=250, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['stop_order', 'id']

    def __str__(self):
        return f"Day {self.day.day_number} #{self.stop_order}: {self.destination.name}"
