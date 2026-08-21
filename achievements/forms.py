from django import forms
from .models import Achievement


class AchievementForm(forms.ModelForm):

    class Meta:
        model = Achievement

        fields = [
            'title',
            'achievement_type',
            'organization',
            'description',
            'certificate_id',
            'proof',
            'skills',
        ]

        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter achievement title'
                }
            ),

            'achievement_type': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'organization': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Example: IBM, Google, Coursera'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Describe your achievement'
                }
            ),

            'certificate_id': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Certificate ID if available'
                }
            ),

            'proof': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'skills': forms.SelectMultiple(
                attrs={
                    'class': 'form-select'
                }
            ),
        }