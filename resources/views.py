from django.shortcuts import render
from .models import VisitorResource


def resources_index_view(request):
    resources = VisitorResource.objects.filter(is_active=True)
    grouped = {
        'guidelines': resources.filter(resource_type='guideline'),
        'safety': resources.filter(resource_type='safety'),
        'responsible': resources.filter(resource_type='responsible_tourism'),
        'transport': resources.filter(resource_type='transport'),
        'accommodation': resources.filter(resource_type='accommodation'),
        'official_links': resources.filter(resource_type='official_link'),
        'emergency': resources.filter(resource_type='emergency'),
        'faqs': resources.filter(resource_type='faq'),
    }
    return render(request, 'resources/index.html', {'grouped': grouped})
