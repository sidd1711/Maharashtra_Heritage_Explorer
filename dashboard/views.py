from functools import wraps
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from destinations.models import Destination, DestinationCategory, DestinationImage
from heritage.models import HeritageArticle
from itineraries.models import TravelItinerary
from resources.models import VisitorResource
from reviews.models import DestinationReview
from .forms import (
    CategoryForm,
    DestinationForm,
    DestinationImageForm,
    HeritageArticleForm,
    VisitorResourceForm,
)


def staff_required(view_func):
    @wraps(view_func)
    @login_required
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied('Administrator privileges are required.')
        return view_func(request, *args, **kwargs)

    return _wrapped


@staff_required
def overview_view(request):
    total_destinations = Destination.objects.count()
    total_users = User.objects.count()
    total_itineraries = TravelItinerary.objects.count()
    total_articles = HeritageArticle.objects.count()

    review_stats = {
        'total': DestinationReview.objects.count(),
        'pending': DestinationReview.objects.filter(status='pending').count(),
        'approved': DestinationReview.objects.filter(status='approved').count(),
        'rejected': DestinationReview.objects.filter(status='rejected').count(),
    }

    category_data = list(
        DestinationCategory.objects.annotate(count=Count('destinations'))
        .values('name', 'count')
        .order_by('-count')
    )
    region_data = list(
        Destination.objects.values('district__region__name')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

    recent_reviews = DestinationReview.objects.select_related('destination', 'user')[:5]

    return render(
        request,
        'dashboard/overview.html',
        {
            'total_destinations': total_destinations,
            'total_users': total_users,
            'total_itineraries': total_itineraries,
            'total_articles': total_articles,
            'review_stats': review_stats,
            'category_labels': [c['name'] for c in category_data],
            'category_counts': [c['count'] for c in category_data],
            'region_labels': [r['district__region__name'] for r in region_data],
            'region_counts': [r['count'] for r in region_data],
            'recent_reviews': recent_reviews,
        },
    )


@staff_required
def destination_manage_list(request):
    destinations = Destination.objects.select_related(
        'category', 'district', 'district__region'
    ).order_by('-created_at')
    return render(
        request, 'dashboard/destinations_list.html', {'destinations': destinations}
    )


@staff_required
def destination_create_edit(request, pk=None):
    instance = get_object_or_404(Destination, pk=pk) if pk else None
    if request.method == 'POST':
        form = DestinationForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f'Destination "{obj.name}" saved.')
            return redirect('dashboard:destinations')
    else:
        form = DestinationForm(instance=instance)
    return render(
        request,
        'dashboard/form_page.html',
        {
            'form': form,
            'page_title': f'Edit {instance.name}' if instance else 'Add New Destination',
            'back_url': 'dashboard:destinations',
        },
    )


@staff_required
@require_POST
def destination_delete(request, pk):
    obj = get_object_or_404(Destination, pk=pk)
    name = obj.name
    obj.delete()
    messages.info(request, f'Destination "{name}" deleted.')
    return redirect('dashboard:destinations')


@staff_required
def categories_manage(request):
    categories = DestinationCategory.objects.annotate(dest_count=Count('destinations'))
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            cat = form.save()
            messages.success(request, f'Category "{cat.name}" created.')
            return redirect('dashboard:categories')
    else:
        form = CategoryForm()
    return render(
        request,
        'dashboard/categories.html',
        {'categories': categories, 'form': form},
    )


@staff_required
def images_manage(request):
    images = DestinationImage.objects.select_related('destination').order_by('-created_at')
    if request.method == 'POST':
        form = DestinationImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Gallery image uploaded.')
            return redirect('dashboard:images')
    else:
        form = DestinationImageForm()
    return render(request, 'dashboard/images.html', {'images': images, 'form': form})


@staff_required
@require_POST
def image_delete(request, pk):
    img = get_object_or_404(DestinationImage, pk=pk)
    img.delete()
    messages.info(request, 'Gallery image removed.')
    return redirect('dashboard:images')


@staff_required
def articles_manage_list(request):
    articles = HeritageArticle.objects.all()
    return render(request, 'dashboard/articles_list.html', {'articles': articles})


@staff_required
def article_create_edit(request, pk=None):
    instance = get_object_or_404(HeritageArticle, pk=pk) if pk else None
    if request.method == 'POST':
        form = HeritageArticleForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f'Article "{obj.title}" saved.')
            return redirect('dashboard:articles')
    else:
        form = HeritageArticleForm(instance=instance)
    return render(
        request,
        'dashboard/form_page.html',
        {
            'form': form,
            'page_title': f'Edit Article' if instance else 'Add Heritage Article',
            'back_url': 'dashboard:articles',
        },
    )


@staff_required
@require_POST
def article_delete(request, pk):
    obj = get_object_or_404(HeritageArticle, pk=pk)
    obj.delete()
    messages.info(request, 'Article deleted.')
    return redirect('dashboard:articles')


@staff_required
def resources_manage_list(request):
    resources = VisitorResource.objects.all()
    return render(request, 'dashboard/resources_list.html', {'resources': resources})


@staff_required
def resource_create_edit(request, pk=None):
    instance = get_object_or_404(VisitorResource, pk=pk) if pk else None
    if request.method == 'POST':
        form = VisitorResourceForm(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Visitor resource saved.')
            return redirect('dashboard:resources')
    else:
        form = VisitorResourceForm(instance=instance)
    return render(
        request,
        'dashboard/form_page.html',
        {
            'form': form,
            'page_title': 'Edit Resource' if instance else 'Add Visitor Resource',
            'back_url': 'dashboard:resources',
        },
    )


@staff_required
def reviews_manage(request):
    status_filter = request.GET.get('status', '')
    reviews = DestinationReview.objects.select_related('destination', 'user')
    if status_filter:
        reviews = reviews.filter(status=status_filter)
    return render(
        request,
        'dashboard/reviews_list.html',
        {'reviews': reviews, 'status_filter': status_filter},
    )


@staff_required
@require_POST
def review_moderate(request, pk, action):
    review = get_object_or_404(DestinationReview, pk=pk)
    if action in ('approved', 'rejected', 'pending'):
        review.status = action
        review.save(update_fields=['status', 'updated_at'])
        messages.success(request, f'Review marked as {action}.')
    return redirect('dashboard:reviews')


@staff_required
def users_manage(request):
    users = User.objects.select_related('profile').order_by('-date_joined')
    return render(request, 'dashboard/users_list.html', {'users': users})
