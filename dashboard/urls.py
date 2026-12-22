from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.overview_view, name='overview'),
    path('destinations/', views.destination_manage_list, name='destinations'),
    path('destinations/add/', views.destination_create_edit, name='destination_add'),
    path('destinations/<int:pk>/edit/', views.destination_create_edit, name='destination_edit'),
    path('destinations/<int:pk>/delete/', views.destination_delete, name='destination_delete'),
    path('categories/', views.categories_manage, name='categories'),
    path('images/', views.images_manage, name='images'),
    path('images/<int:pk>/delete/', views.image_delete, name='image_delete'),
    path('articles/', views.articles_manage_list, name='articles'),
    path('articles/add/', views.article_create_edit, name='article_add'),
    path('articles/<int:pk>/edit/', views.article_create_edit, name='article_edit'),
    path('articles/<int:pk>/delete/', views.article_delete, name='article_delete'),
    path('resources/', views.resources_manage_list, name='resources'),
    path('resources/add/', views.resource_create_edit, name='resource_add'),
    path('resources/<int:pk>/edit/', views.resource_create_edit, name='resource_edit'),
    path('reviews/', views.reviews_manage, name='reviews'),
    path('reviews/<int:pk>/<str:action>/', views.review_moderate, name='review_moderate'),
    path('users/', views.users_manage, name='users'),
]
