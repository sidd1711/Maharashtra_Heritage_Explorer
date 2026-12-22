from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import IntegrityError
from django.db.models import Avg, Count, F, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from heritage.models import HeritageArticle
from reviews.forms import DestinationReviewForm
from reviews.models import DestinationReview
from .models import Destination, DestinationCategory, Favorite, Region


def home_view(request):
    featured_destinations = (
        Destination.objects.filter(is_featured=True)
        .select_related('category', 'district', 'district__region')
        .prefetch_related('images')[:6]
    )
    popular_destinations = (
        Destination.objects.filter(is_popular=True)
        .select_related('category', 'district', 'district__region')
        .prefetch_related('images')[:4]
    )
    recent_destinations = (
        Destination.objects.select_related('category', 'district', 'district__region')
        .prefetch_related('images')
        .order_by('-created_at')[:4]
    )
    categories = DestinationCategory.objects.annotate(dest_count=Count('destinations'))
    regions = Region.objects.all()
    featured_articles = HeritageArticle.objects.filter(is_published=True)[:3]
    map_destinations = list(
        Destination.objects.select_related('category', 'district').values(
            'name', 'slug', 'latitude', 'longitude', 'category__name', 'district__name'
        )
    )

    return render(
        request,
        'home.html',
        {
            'featured_destinations': featured_destinations,
            'popular_destinations': popular_destinations,
            'recent_destinations': recent_destinations,
            'categories': categories,
            'regions': regions,
            'featured_articles': featured_articles,
            'map_destinations': map_destinations,
        },
    )


def destination_list_view(request):
    queryset = (
        Destination.objects.select_related('category', 'district', 'district__region')
        .prefetch_related('images')
        .all()
    )

    q = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    region_slug = request.GET.get('region', '').strip()
    sort = request.GET.get('sort', 'name').strip()

    if q:
        queryset = queryset.filter(
            Q(name__icontains=q)
            | Q(short_description__icontains=q)
            | Q(district__name__icontains=q)
            | Q(district__region__name__icontains=q)
        )
    if category_slug:
        queryset = queryset.filter(category__slug=category_slug)
    if region_slug:
        queryset = queryset.filter(district__region__slug=region_slug)

    if sort == 'popular':
        queryset = queryset.order_by('-views_count', 'name')
    elif sort == 'recent':
        queryset = queryset.order_by('-created_at')
    else:
        queryset = queryset.order_by('name')

    paginator = Paginator(queryset, 9)
    page_obj = paginator.get_page(request.GET.get('page'))

    query_params = request.GET.copy()
    query_params.pop('page', None)

    return render(
        request,
        'destinations/list.html',
        {
            'page_obj': page_obj,
            'categories': DestinationCategory.objects.all(),
            'regions': Region.objects.all(),
            'selected_q': q,
            'selected_category': category_slug,
            'selected_region': region_slug,
            'selected_sort': sort,
            'query_string': query_params.urlencode(),
        },
    )


def destination_detail_view(request, slug):
    destination = get_object_or_404(
        Destination.objects.select_related('category', 'district', 'district__region'),
        slug=slug,
    )
    Destination.objects.filter(pk=destination.pk).update(views_count=F('views_count') + 1)

    gallery_images = destination.images.all()
    approved_reviews = (
        DestinationReview.objects.filter(destination=destination, status='approved')
        .select_related('user')
    )
    rating_summary = approved_reviews.aggregate(avg=Avg('rating'), total=Count('id'))

    is_favorite = False
    user_review = None
    review_form = None
    if request.user.is_authenticated:
        if getattr(settings, 'IS_VERCEL', False):
            is_favorite = destination.id in request.session.get('favorites', [])
        else:
            is_favorite = Favorite.objects.filter(
                user=request.user, destination=destination
            ).exists()
        user_review = DestinationReview.objects.filter(
            user=request.user, destination=destination
        ).first()
        review_form = DestinationReviewForm(instance=user_review)
        if not user_review and getattr(settings, 'IS_VERCEL', False):
            sess_rev = next(
                (r for r in request.session.get('user_reviews', []) if r.get('destination_id') == destination.id),
                None,
            )
            if sess_rev:
                user_review = sess_rev
                review_form = DestinationReviewForm(initial={
                    'rating': sess_rev.get('rating', 5),
                    'title': sess_rev.get('title', ''),
                    'comment': sess_rev.get('comment', ''),
                })

    related_destinations = (
        Destination.objects.filter(
            Q(district__region=destination.district.region) | Q(category=destination.category)
        )
        .exclude(pk=destination.pk)
        .select_related('category', 'district', 'district__region')
        .distinct()[:3]
    )

    return render(
        request,
        'destinations/detail.html',
        {
            'destination': destination,
            'gallery_images': gallery_images,
            'approved_reviews': approved_reviews,
            'avg_rating': rating_summary['avg'],
            'review_count': rating_summary['total'],
            'is_favorite': is_favorite,
            'user_review': user_review,
            'review_form': review_form,
            'related_destinations': related_destinations,
        },
    )


@login_required
def toggle_favorite_view(request, slug):
    destination = get_object_or_404(Destination, slug=slug)
    if request.method != 'POST':
        return redirect(destination.get_absolute_url())

    try:
        if getattr(settings, 'IS_VERCEL', False):
            fav_ids = list(request.session.get('favorites', []))
            if destination.id in fav_ids:
                fav_ids.remove(destination.id)
                messages.info(request, f'Removed "{destination.name}" from your saved destinations.')
            else:
                fav_ids.append(destination.id)
                messages.success(request, f'Saved "{destination.name}" to your favorites.')
            request.session['favorites'] = fav_ids
            request.session.modified = True
        else:
            fav, created = Favorite.objects.get_or_create(
                user=request.user, destination=destination
            )
            if not created:
                fav.delete()
                messages.info(request, f'Removed "{destination.name}" from your saved destinations.')
            else:
                messages.success(request, f'Saved "{destination.name}" to your favorites.')
    except IntegrityError:
        messages.success(request, f'Saved "{destination.name}" to your favorites.')

    next_url = request.POST.get('next', '')
    if not url_has_allowed_host_and_scheme(
        next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
    ):
        next_url = destination.get_absolute_url()
    return redirect(next_url)
