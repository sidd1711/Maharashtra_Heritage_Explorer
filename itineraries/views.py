import json
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from destinations.models import Destination
from .forms import TravelItineraryForm
from .models import ItineraryDay, ItineraryStop, TravelItinerary, haversine_km


def _save_itinerary_stops(itinerary, stops_payload):
    """Replace days and stops for an itinerary from validated JSON payload."""
    itinerary.days.all().delete()
    duration = max(1, itinerary.duration_days)
    days_map = {}
    for day_num in range(1, duration + 1):
        days_map[day_num] = ItineraryDay.objects.create(
            itinerary=itinerary, day_number=day_num, title=f'Day {day_num}'
        )

    dest_ids = {int(item['destination_id']) for item in stops_payload if item.get('destination_id')}
    dest_map = Destination.objects.in_bulk(dest_ids)

    day_counters = {d: 0 for d in days_map}
    for item in stops_payload:
        dest_id = int(item.get('destination_id', 0))
        day_num = int(item.get('day', 1))
        if day_num not in days_map:
            day_num = 1
        dest = dest_map.get(dest_id)
        if not dest:
            continue
        day_counters[day_num] += 1
        ItineraryStop.objects.create(
            day=days_map[day_num],
            destination=dest,
            stop_order=day_counters[day_num],
            notes=str(item.get('notes', ''))[:250],
        )


def planner_view(request, pk=None):
    itinerary = None
    existing_stops = []
    if pk is not None:
        if not request.user.is_authenticated:
            return redirect('accounts:login')
        itinerary = get_object_or_404(TravelItinerary, pk=pk, user=request.user)
        for day in itinerary.days.prefetch_related('stops__destination').all():
            for stop in day.stops.all():
                existing_stops.append(
                    {
                        'destination_id': stop.destination.id,
                        'name': stop.destination.name,
                        'district': stop.destination.district.name,
                        'latitude': float(stop.destination.latitude),
                        'longitude': float(stop.destination.longitude),
                        'estimated_cost_inr': stop.destination.estimated_cost_inr,
                        'day': day.day_number,
                        'notes': stop.notes,
                    }
                )

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.warning(request, 'Please log in to save your itinerary.')
            return redirect('accounts:login')
        form = TravelItineraryForm(request.POST, instance=itinerary)
        raw_stops = request.POST.get('stops_json', '[]')
        try:
            stops_payload = json.loads(raw_stops)
        except json.JSONDecodeError:
            stops_payload = []

        if form.is_valid():
            with transaction.atomic():
                saved = form.save(commit=False)
                saved.user = request.user
                saved.save()
                _save_itinerary_stops(saved, stops_payload)
            messages.success(request, f'Itinerary "{saved.title}" saved successfully.')
            return redirect('itineraries:detail', pk=saved.pk)
    else:
        form = TravelItineraryForm(instance=itinerary)
        add_id = request.GET.get('add')
        if add_id and add_id.isdigit():
            pre_dest = Destination.objects.select_related('district').filter(pk=int(add_id)).first()
            if pre_dest:
                existing_stops.append(
                    {
                        'destination_id': pre_dest.id,
                        'name': pre_dest.name,
                        'district': pre_dest.district.name,
                        'latitude': float(pre_dest.latitude),
                        'longitude': float(pre_dest.longitude),
                        'estimated_cost_inr': pre_dest.estimated_cost_inr,
                        'day': 1,
                        'notes': '',
                    }
                )

    destinations = Destination.objects.select_related(
        'category', 'district', 'district__region'
    ).order_by('name')
    destinations_json = [
        {
            'id': d.id,
            'name': d.name,
            'category': d.category.name,
            'district': d.district.name,
            'region': d.district.region.name,
            'latitude': float(d.latitude),
            'longitude': float(d.longitude),
            'estimated_cost_inr': d.estimated_cost_inr,
        }
        for d in destinations
    ]

    return render(
        request,
        'itineraries/planner.html',
        {
            'form': form,
            'itinerary': itinerary,
            'destinations': destinations,
            'destinations_json': destinations_json,
            'existing_stops_json': existing_stops,
        },
    )


@login_required
def itinerary_list_view(request):
    itineraries = TravelItinerary.objects.filter(user=request.user).prefetch_related(
        'days__stops__destination'
    )
    return render(request, 'itineraries/list.html', {'itineraries': itineraries})


@login_required
def itinerary_detail_view(request, pk):
    itinerary = get_object_or_404(TravelItinerary, pk=pk, user=request.user)
    days = itinerary.days.prefetch_related(
        'stops__destination',
        'stops__destination__category',
        'stops__destination__district',
    ).all()

    ordered_stops = []
    for day in days:
        for stop in day.stops.all():
            ordered_stops.append(stop)

    segments = []
    for i in range(len(ordered_stops) - 1):
        d1 = ordered_stops[i].destination
        d2 = ordered_stops[i + 1].destination
        segments.append(
            {
                'from': d1.name,
                'to': d2.name,
                'km': haversine_km(d1.latitude, d1.longitude, d2.latitude, d2.longitude),
            }
        )

    map_points = [
        {
            'name': s.destination.name,
            'day': s.day.day_number,
            'lat': float(s.destination.latitude),
            'lng': float(s.destination.longitude),
            'url': s.destination.get_absolute_url(),
        }
        for s in ordered_stops
    ]

    return render(
        request,
        'itineraries/detail.html',
        {
            'itinerary': itinerary,
            'days': days,
            'segments': segments,
            'total_km': itinerary.approximate_total_distance_km(),
            'estimated_cost': itinerary.estimated_entry_cost_inr(),
            'map_points': map_points,
        },
    )


@login_required
@require_POST
def itinerary_delete_view(request, pk):
    itinerary = get_object_or_404(TravelItinerary, pk=pk, user=request.user)
    title = itinerary.title
    itinerary.delete()
    messages.info(request, f'Itinerary "{title}" deleted.')
    return redirect('itineraries:list')
