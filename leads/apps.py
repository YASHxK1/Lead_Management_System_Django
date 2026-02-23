"""
apps.py - Configuration for the leads app.
This tells Django about our app's name.
"""

from django.apps import AppConfig


class LeadsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'leads'
