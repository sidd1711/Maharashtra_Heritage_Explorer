from django.contrib import admin
from .models import HeritageArticle


@admin.register(HeritageArticle)
class HeritageArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'topic', 'is_published', 'created_at')
    list_filter = ('topic', 'is_published')
    search_fields = ('title', 'summary', 'content')
    prepopulated_fields = {'slug': ('title',)}
