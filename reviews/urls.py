from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('submit/<slug:slug>/', views.submit_review_view, name='submit'),
    path('delete/<int:pk>/', views.delete_review_view, name='delete'),
]
