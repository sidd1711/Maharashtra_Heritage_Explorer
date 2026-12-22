from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    """Abstract base model providing created_at and updated_at timestamps."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Region(TimeStampedModel):
    """Geographical and cultural regions of Maharashtra (e.g., Konkan, Marathwada)."""

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class District(TimeStampedModel):
    """Administrative districts within a Maharashtra region."""

    region = models.ForeignKey(Region, on_delete=models.PROTECT, related_name='districts')
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.region.name})"


class DestinationCategory(TimeStampedModel):
    """Heritage & tourism category (e.g., Historical Forts, Ancient Caves)."""

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    icon_class = models.CharField(
        max_length=60,
        default='fa-solid fa-landmark',
        help_text='Font Awesome CSS class (e.g. fa-solid fa-fort-awesome)',
    )
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'Destination Categories'
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Destination(TimeStampedModel):
    """Core heritage or tourism destination record."""

    name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.ForeignKey(
        DestinationCategory, on_delete=models.PROTECT, related_name='destinations'
    )
    district = models.ForeignKey(
        District, on_delete=models.PROTECT, related_name='destinations'
    )
    short_description = models.CharField(max_length=350)
    historical_background = models.TextField()
    cultural_importance = models.TextField()
    cover_image = models.ImageField(upload_to='destinations/covers/', blank=True, null=True)
    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        validators=[MinValueValidator(-90), MaxValueValidator(90)],
    )
    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        validators=[MinValueValidator(-180), MaxValueValidator(180)],
    )
    visiting_hours = models.CharField(max_length=200, blank=True)
    entry_fee = models.CharField(max_length=200, blank=True)
    estimated_cost_inr = models.PositiveIntegerField(
        blank=True,
        null=True,
        help_text='Verified approximate entry cost in INR for itinerary estimates.',
    )
    accessibility_info = models.TextField(blank=True)
    best_season = models.CharField(max_length=150, blank=True)
    travel_tips = models.TextField(blank=True)
    nearby_attractions = models.TextField(blank=True)
    source_reference = models.CharField(max_length=300, blank=True)
    is_featured = models.BooleanField(default=False, db_index=True)
    is_popular = models.BooleanField(default=False, db_index=True)
    views_count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['is_featured', 'is_popular']),
            models.Index(fields=['category', 'district']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('destinations:detail', kwargs={'slug': self.slug})

    @property
    def display_visiting_hours(self):
        return self.visiting_hours.strip() or 'Information not available'

    @property
    def display_entry_fee(self):
        return self.entry_fee.strip() or 'Information not available'

    @property
    def display_accessibility(self):
        return self.accessibility_info.strip() or 'Information not available'

    @property
    def display_best_season(self):
        return self.best_season.strip() or 'Information not available'

    def __str__(self):
        return f"{self.name} ({self.district.name})"


class DestinationImage(TimeStampedModel):
    """Gallery photographs for a destination."""

    destination = models.ForeignKey(
        Destination, on_delete=models.CASCADE, related_name='images'
    )
    image = models.ImageField(upload_to='destinations/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    alt_text = models.CharField(max_length=200)
    display_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'id']

    def __str__(self):
        return f"{self.destination.name} - Image #{self.id}"


class Favorite(TimeStampedModel):
    """User's saved/favorite destinations."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    destination = models.ForeignKey(
        Destination, on_delete=models.CASCADE, related_name='favorited_by'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'destination'], name='unique_user_destination_favorite'
            )
        ]
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} -> {self.destination.name}"
