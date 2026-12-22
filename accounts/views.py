import logging
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.core.cache import cache
from django.shortcuts import redirect, render
from destinations.models import Destination, Favorite
from itineraries.models import TravelItinerary
from reviews.models import DestinationReview
from .forms import UserProfileForm, UserRegistrationForm

security_logger = logging.getLogger('heritage.security')
MAX_LOGIN_ATTEMPTS = 5
LOCKOUT_SECONDS = 300


def _client_ip(request):
    forwarded = request.META.get('HTTP_X_FORWARDED_FOR', '')
    if forwarded:
        return forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR', 'unknown')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:profile')
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Welcome to Maharashtra Heritage Explorer! Your account is ready.')
            return redirect('accounts:profile')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})


class HeritageLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def _rate_key(self, request):
        ip = _client_ip(request)
        username = (request.POST.get('username') or '').strip().lower()
        return f'login_fail:{ip}:{username}'

    def post(self, request, *args, **kwargs):
        key = self._rate_key(request)
        attempts = cache.get(key, 0)
        if attempts >= MAX_LOGIN_ATTEMPTS:
            security_logger.warning(
                'Login temporarily locked for IP=%s username=%s',
                _client_ip(request),
                (request.POST.get('username') or '').strip().lower(),
            )
            messages.error(
                request,
                'Too many failed login attempts. Please wait 5 minutes before trying again.',
            )
            form = self.get_form()
            return self.render_to_response(self.get_context_data(form=form), status=429)
        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        cache.delete(self._rate_key(self.request))
        return super().form_valid(form)

    def form_invalid(self, form):
        key = self._rate_key(self.request)
        attempts = cache.get(key, 0) + 1
        cache.set(key, attempts, LOCKOUT_SECONDS)
        security_logger.warning(
            'Failed login attempt (%s/%s) from IP=%s',
            attempts,
            MAX_LOGIN_ATTEMPTS,
            _client_ip(self.request),
        )
        return super().form_invalid(form)


class HeritageLogoutView(LogoutView):
    next_page = 'destinations:home'


@login_required
def profile_view(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            request.user.first_name = form.cleaned_data.get('first_name', '')
            request.user.last_name = form.cleaned_data.get('last_name', '')
            request.user.email = form.cleaned_data.get('email', request.user.email)
            request.user.save()
            form.save()
            messages.success(request, 'Your profile has been updated.')
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=profile, user=request.user)

    if getattr(settings, 'IS_VERCEL', False):
        fav_ids = request.session.get('favorites', [])
        favorite_destinations = list(
            Destination.objects.filter(id__in=fav_ids)
            .select_related('category', 'district', 'district__region')
            .prefetch_related('images')
        )
    else:
        favorites = (
            Favorite.objects.filter(user=request.user)
            .select_related(
                'destination', 'destination__category', 'destination__district', 'destination__district__region'
            )
            .prefetch_related('destination__images')
        )
        favorite_destinations = [fav.destination for fav in favorites]

    itineraries = TravelItinerary.objects.filter(user=request.user)
    if getattr(settings, 'IS_VERCEL', False):
        user_reviews = request.session.get('user_reviews', [])
    else:
        db_reviews = DestinationReview.objects.filter(user=request.user).select_related('destination')
        user_reviews = [
            {
                'destination_name': rev.destination.name,
                'destination_url': rev.destination.get_absolute_url(),
                'rating': rev.rating,
                'comment': rev.comment,
                'status': rev.status,
                'status_display': rev.get_status_display(),
            }
            for rev in db_reviews
        ]

    return render(
        request,
        'accounts/profile.html',
        {
            'form': form,
            'favorite_destinations': favorite_destinations,
            'itineraries': itineraries,
            'user_reviews': user_reviews,
        },
    )
