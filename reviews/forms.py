from django import forms
from .models import DestinationReview


class DestinationReviewForm(forms.ModelForm):
    class Meta:
        model = DestinationReview
        fields = ('rating', 'title', 'comment')
        widgets = {
            'rating': forms.Select(
                choices=[(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(5, 0, -1)],
                attrs={'class': 'form-select'},
            ),
            'title': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Summarize your visit'}
            ),
            'comment': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Share historical impressions, accessibility notes, or helpful tips...',
                }
            ),
        }
