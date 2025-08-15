from django import forms
from .models import RiskCategory, RiskAssessment


class RiskForm(forms.ModelForm):  # This must match exactly what you're importing
    class Meta:
        model = RiskAssessment
        fields = ['title', 'category', 'likelihood', 'impact', 'description']

class RiskCategoryForm(forms.ModelForm):
    class Meta:
        model = RiskCategory
        fields = [
            'name','description'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Financial, Reputational damage, Regulatory, Security, Employees'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
        }


class RiskAssessmentForm(forms.ModelForm):
    class Meta:
        model = RiskAssessment
        fields = ['title', 'category', 'likelihood', 'impact', 'description']  # Include only existing fields
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'likelihood': forms.Select(attrs={'class': 'form-control'}),
            'impact': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
