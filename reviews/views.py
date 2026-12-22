from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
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
    dest_slug = review.destination.slug
    review.delete()
    messages.info(request, 'Your review has been deleted.')
    return redirect('destinations:detail', slug=dest_slug)
