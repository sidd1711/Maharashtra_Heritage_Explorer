from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('submit/<slug:slug>/', views.submit_review_view, name='submit'),
    path('delete/<int:pk>/', views.delete_review_view, name='delete'),
    path('delete-site/<slug:slug>/', views.delete_destination_review_view, name='delete_by_destination'),
]
