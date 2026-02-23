"""
forms.py - Django forms for the Lead Management System.
Forms handle user input validation and rendering HTML form fields.
We use ModelForm which automatically creates form fields from our model.
"""

from django import forms
from .models import Lead


class LeadForm(forms.ModelForm):
    """
    Form for creating and updating leads.
    ModelForm automatically generates fields based on the Lead model.
    """

    class Meta:
        model = Lead  # This form is based on the Lead model
        # Which fields to show in the form
        fields = ['name', 'destination', 'budget', 'travel_date', 'status', 'assigned_agent']

        # Custom widgets to add Bootstrap CSS classes and date picker
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter customer name'
            }),
            'destination': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter destination (e.g., Goa, Maldives)'
            }),
            'budget': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter budget in INR'
            }),
            'travel_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'  # This shows a date picker in the browser
            }),
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
            'assigned_agent': forms.Select(attrs={
                'class': 'form-control'
            }),
        }


class LeadFilterForm(forms.Form):
    """
    Simple form for filtering leads by status and travel date.
    This is NOT a ModelForm because we are not saving data,
    just using it to filter/search.
    """

    # Status filter - optional, so we add an empty choice "All"
    status = forms.ChoiceField(
        choices=[('', 'All Statuses')] + Lead.STATUS_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    # Date filter - optional
    travel_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
