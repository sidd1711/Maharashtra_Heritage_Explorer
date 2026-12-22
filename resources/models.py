from django.db import models


class VisitorResource(models.Model):
    """Practical visitor information, safety guidelines, official links, and FAQs."""

    TYPE_CHOICES = [
        ('guideline', 'Travel Guidelines'),
        ('safety', 'Visitor Safety'),
        ('responsible_tourism', 'Responsible Tourism'),
        ('transport', 'Local Transportation'),
        ('accommodation', 'Accommodation Guidance'),
        ('official_link', 'Official Tourism Resources'),
        ('emergency', 'Verified Emergency Contacts'),
        ('faq', 'Frequently Asked Questions'),
    ]

    title = models.CharField(max_length=200)
    resource_type = models.CharField(max_length=40, choices=TYPE_CHOICES, db_index=True)
    content = models.TextField()
    external_url = models.URLField(blank=True)
    contact_info = models.CharField(max_length=150, blank=True)
    display_order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['resource_type', 'display_order', 'title']

    def __str__(self):
        return f"[{self.get_resource_type_display()}] {self.title}"
