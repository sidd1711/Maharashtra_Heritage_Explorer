from django.contrib import admin
from .models import ItineraryDay, ItineraryStop, TravelItinerary


class ItineraryDayInline(admin.TabularInline):
    model = ItineraryDay
    extra = 1


@admin.register(TravelItinerary)
class TravelItineraryAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'duration_days', 'start_date', 'updated_at')
    search_fields = ('title', 'user__username')
    inlines = [ItineraryDayInline]


@admin.register(ItineraryStop)
class ItineraryStopAdmin(admin.ModelAdmin):
    list_display = ('day', 'destination', 'stop_order')
