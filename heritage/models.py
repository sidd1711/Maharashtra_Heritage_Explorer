from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class HeritageArticle(models.Model):
    """Editorial article for the Culture & Heritage Hub."""

    TOPIC_CHOICES = [
        ('maratha_history', 'Maratha History'),
        ('personalities', 'Historical Personalities'),
        ('festivals', 'Traditional Festivals'),
        ('traditions', 'Regional Traditions & Practices'),
        ('architecture', 'Local Architecture'),
        ('stories', 'Historical Stories'),
        ('conservation', 'Heritage Conservation'),
    ]

    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    topic = models.CharField(max_length=50, choices=TOPIC_CHOICES, db_index=True)
    summary = models.CharField(max_length=350)
    content = models.TextField()
    cover_image = models.ImageField(upload_to='heritage/', blank=True, null=True)
    references = models.TextField(blank=True)
    is_published = models.BooleanField(default=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('heritage:detail', kwargs={'slug': self.slug})

    @property
    def reading_time_minutes(self):
        words = len(self.content.split())
        return max(1, round(words / 200))

    def __str__(self):
        return self.title
