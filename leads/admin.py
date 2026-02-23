"""
admin.py - Register our models with Django's admin panel.
This lets us manage leads through Django's built-in admin interface.
"""

from django.contrib import admin
from .models import Lead


# Register the Lead model so it shows up in the admin panel
@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    """Customize how leads appear in the admin panel."""

    # Columns to show in the admin list view
    list_display = ['name', 'destination', 'budget', 'status', 'assigned_agent', 'travel_date', 'created_at']

    # Add filters on the right sidebar
    list_filter = ['status', 'travel_date']

    # Add a search bar that searches these fields
    search_fields = ['name', 'destination']
