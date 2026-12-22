from django import forms
from config.validators import validate_image_file
from destinations.models import Destination, DestinationCategory, DestinationImage
from heritage.models import HeritageArticle
from resources.models import VisitorResource


class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault('class', 'form-check-input')
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.setdefault('class', 'form-select')
            else:
                field.widget.attrs.setdefault('class', 'form-control')

    def clean(self):
        cleaned = super().clean()
        for field_name in ('cover_image', 'image'):
            uploaded = cleaned.get(field_name)
            if uploaded and hasattr(uploaded, 'content_type'):
                validate_image_file(uploaded)
        return cleaned


class DestinationForm(StyledModelForm):
    class Meta:
        model = Destination
        fields = (
            'name',
            'category',
            'district',
            'short_description',
            'historical_background',
            'cultural_importance',
            'cover_image',
            'latitude',
            'longitude',
            'visiting_hours',
            'entry_fee',
            'estimated_cost_inr',
            'accessibility_info',
            'best_season',
            'travel_tips',
            'nearby_attractions',
            'source_reference',
            'is_featured',
            'is_popular',
        )
        widgets = {
            'historical_background': forms.Textarea(attrs={'rows': 4}),
            'cultural_importance': forms.Textarea(attrs={'rows': 3}),
            'accessibility_info': forms.Textarea(attrs={'rows': 2}),
            'travel_tips': forms.Textarea(attrs={'rows': 2}),
            'nearby_attractions': forms.Textarea(attrs={'rows': 2}),
        }


class DestinationImageForm(StyledModelForm):
    class Meta:
        model = DestinationImage
        fields = ('destination', 'image', 'caption', 'alt_text', 'display_order')


class CategoryForm(StyledModelForm):
    class Meta:
        model = DestinationCategory
        fields = ('name', 'icon_class', 'description')
        widgets = {'description': forms.Textarea(attrs={'rows': 3})}


class HeritageArticleForm(StyledModelForm):
    class Meta:
        model = HeritageArticle
        fields = ('title', 'topic', 'summary', 'content', 'cover_image', 'references', 'is_published')
        widgets = {
            'content': forms.Textarea(attrs={'rows': 6}),
            'references': forms.Textarea(attrs={'rows': 2}),
        }


class VisitorResourceForm(StyledModelForm):
    class Meta:
        model = VisitorResource
        fields = (
            'title',
            'resource_type',
            'content',
            'external_url',
            'contact_info',
            'display_order',
            'is_active',
        )
        widgets = {'content': forms.Textarea(attrs={'rows': 3})}
