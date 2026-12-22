from django.contrib import admin
from .models import VisitorResource


@admin.register(VisitorResource)
class VisitorResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'resource_type', 'display_order', 'is_active')
    list_filter = ('resource_type', 'is_active')
    search_fields = ('title', 'content')
