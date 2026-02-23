"""
URL configuration for the leadcrm project.
This is the main URL file that connects all the URLs together.
"""

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    # Admin panel URL
    path('admin/', admin.site.urls),

    # Authentication URLs (login, logout) - Django's built-in views
    path('accounts/', include('django.contrib.auth.urls')),

    # Our leads app URLs
    path('leads/', include('leads.urls')),

    # Redirect the home page to the leads list
    path('', lambda request: redirect('lead_list')),
]
