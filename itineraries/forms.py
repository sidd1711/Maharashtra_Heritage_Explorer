from django import forms
from .models import TravelItinerary


class TravelItineraryForm(forms.ModelForm):
    class Meta:
        model = TravelItinerary
        fields = ('title', 'description', 'duration_days', 'start_date')
        widgets = {
            'title': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'e.g., Sahyadri Forts & Caves Circuit'}
            ),
            'description': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Optional trip notes...'}
            ),
            'duration_days': forms.NumberInput(
                attrs={'class': 'form-control', 'min': 1, 'max': 14}
            ),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
