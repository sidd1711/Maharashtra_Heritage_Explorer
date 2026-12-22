from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from destinations.models import Destination
from .forms import DestinationReviewForm
from .models import DestinationReview


@login_required
@require_POST
def submit_review_view(request, slug):
    destination = get_object_or_404(Destination, slug=slug)
    existing = DestinationReview.objects.filter(
        destination=destination, user=request.user
    ).first()
    form = DestinationReviewForm(request.POST, instance=existing)
    if form.is_valid():
        review = form.save(commit=False)
        review.destination = destination
        review.user = request.user
        review.status = 'pending'
        review.save()
        if getattr(settings, 'IS_VERCEL', False):
            sess_reviews = [
                r for r in request.session.get('user_reviews', [])
                if r.get('destination_id') != destination.id
            ]
            sess_reviews.insert(0, {
                'destination_id': destination.id,
                'destination_name': destination.name,
                'destination_url': destination.get_absolute_url(),
                'rating': review.rating,
                'title': review.title,
                'comment': review.comment,
                'status': review.status,
                'status_display': review.get_status_display(),
                'created_at': timezone.now().strftime('%b %d, %Y'),
            })
            request.session['user_reviews'] = sess_reviews
            request.session.modified = True
        messages.success(
            request,
            'Thank you! Your review has been submitted for moderation and will appear once approved.',
        )
    else:
        messages.error(request, 'Please provide a valid rating and comment.')
    return redirect('destinations:detail', slug=destination.slug)


@login_required
@require_POST
def delete_review_view(request, pk):
    review = get_object_or_404(DestinationReview, pk=pk, user=request.user)
    dest_id = review.destination.id
    dest_slug = review.destination.slug
    review.delete()
    if getattr(settings, 'IS_VERCEL', False):
        sess_reviews = [
            r for r in request.session.get('user_reviews', [])
            if r.get('destination_id') != dest_id
        ]
        request.session['user_reviews'] = sess_reviews
        request.session.modified = True
    messages.info(request, 'Your review has been deleted.')
    return redirect('destinations:detail', slug=dest_slug)


@login_required
@require_POST
def delete_destination_review_view(request, slug):
    destination = get_object_or_404(Destination, slug=slug)
    DestinationReview.objects.filter(destination=destination, user=request.user).delete()
    if getattr(settings, 'IS_VERCEL', False):
        sess_reviews = [
            r for r in request.session.get('user_reviews', [])
            if r.get('destination_id') != destination.id
        ]
        request.session['user_reviews'] = sess_reviews
        request.session.modified = True
    messages.info(request, 'Your review has been deleted.')
    return redirect('destinations:detail', slug=destination.slug)
