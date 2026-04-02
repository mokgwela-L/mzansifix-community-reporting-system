from django import forms
from .models import Issue

class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ['title', 'category', 'description', 'location', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'e.g. Deep pothole on Main Street'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe the issue in detail...'}),
            'location': forms.TextInput(attrs={'placeholder': 'Address or pin on map below'}),
        }
