from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from destinations.models import Favorite
from itineraries.models import TravelItinerary
from reviews.models import DestinationReview
from .forms import UserProfileForm, UserRegistrationForm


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

    favorites = (
        Favorite.objects.filter(user=request.user)
        .select_related(
            'destination', 'destination__category', 'destination__district', 'destination__district__region'
        )
        .prefetch_related('destination__images')
    )
    itineraries = TravelItinerary.objects.filter(user=request.user)
    reviews = DestinationReview.objects.filter(user=request.user).select_related('destination')

    return render(
        request,
        'accounts/profile.html',
        {
            'form': form,
            'favorites': favorites,
            'itineraries': itineraries,
            'user_reviews': reviews,
        },
    )
