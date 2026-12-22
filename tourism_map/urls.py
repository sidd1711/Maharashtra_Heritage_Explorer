from django.urls import path
from . import views

app_name = 'tourism_map'

urlpatterns = [
    path('', views.map_view, name='map'),
    path('api/destinations/', views.map_destinations_api, name='api_destinations'),
]
