from django.http import JsonResponse
from django.shortcuts import render
from destinations.models import Destination, DestinationCategory, Region


def map_view(request):
    categories = DestinationCategory.objects.all()
    regions = Region.objects.all()
    return render(
        request,
        'tourism_map/map.html',
        {'categories': categories, 'regions': regions},
    )


def map_destinations_api(request):
    qs = Destination.objects.select_related(
        'category', 'district', 'district__region'
    ).all()

    category_slug = request.GET.get('category', '').strip()
    region_slug = request.GET.get('region', '').strip()
    if category_slug:
        qs = qs.filter(category__slug=category_slug)
    if region_slug:
        qs = qs.filter(district__region__slug=region_slug)

    data = []
    for d in qs:
        data.append(
            {
                'id': d.id,
                'name': d.name,
                'slug': d.slug,
                'category': d.category.name,
                'category_slug': d.category.slug,
                'icon_class': d.category.icon_class,
                'district': d.district.name,
                'region': d.district.region.name,
                'region_slug': d.district.region.slug,
                'short_description': d.short_description,
                'latitude': float(d.latitude),
                'longitude': float(d.longitude),
                'url': d.get_absolute_url(),
                'cover_image': d.cover_image.url if d.cover_image else None,
            }
        )
    return JsonResponse({'destinations': data})
