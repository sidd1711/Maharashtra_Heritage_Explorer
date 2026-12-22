from django.urls import path
from . import views

app_name = 'destinations'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('destinations/', views.destination_list_view, name='list'),
    path('destinations/<slug:slug>/', views.destination_detail_view, name='detail'),
    path('destinations/<slug:slug>/favorite/', views.toggle_favorite_view, name='toggle_favorite'),
]
