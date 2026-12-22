from django.contrib import admin
from .models import (
    Destination,
    DestinationCategory,
    DestinationImage,
    District,
    Favorite,
    Region,
)


class DestinationImageInline(admin.TabularInline):
    model = DestinationImage
    extra = 1


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('name', 'region', 'slug')
    list_filter = ('region',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(DestinationCategory)
class DestinationCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon_class', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'district', 'is_featured', 'is_popular', 'views_count')
    list_filter = ('category', 'district__region', 'is_featured', 'is_popular')
    search_fields = ('name', 'short_description', 'district__name')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [DestinationImageInline]


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'destination', 'created_at')
