from django.urls import path
from . import views

app_name = 'itineraries'

urlpatterns = [
    path('', views.itinerary_list_view, name='list'),
    path('planner/', views.planner_view, name='planner'),
    path('<int:pk>/', views.itinerary_detail_view, name='detail'),
    path('<int:pk>/edit/', views.planner_view, name='edit'),
    path('<int:pk>/delete/', views.itinerary_delete_view, name='delete'),
]
