from django.contrib import admin
from .models import DestinationReview


@admin.register(DestinationReview)
class DestinationReviewAdmin(admin.ModelAdmin):
    list_display = ('destination', 'user', 'rating', 'status', 'created_at')
    list_filter = ('status', 'rating')
    search_fields = ('destination__name', 'user__username', 'comment')
