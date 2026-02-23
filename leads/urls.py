"""
urls.py - URL patterns for the leads app.
Each URL pattern maps a URL to a view function.
"""

from django.urls import path
from . import views

urlpatterns = [
    # Dashboard - summary page
    # URL: /leads/dashboard/
    path('dashboard/', views.dashboard, name='dashboard'),

    # Lead List - shows all leads with filters
    # URL: /leads/
    path('', views.lead_list, name='lead_list'),

    # Lead Detail - shows one lead's full details
    # URL: /leads/1/ (where 1 is the lead's ID)
    path('<int:pk>/', views.lead_detail, name='lead_detail'),

    # Create Lead - form to add a new lead
    # URL: /leads/create/
    path('create/', views.lead_create, name='lead_create'),

    # Update Lead - form to edit an existing lead
    # URL: /leads/1/update/
    path('<int:pk>/update/', views.lead_update, name='lead_update'),

    # Delete Lead - confirmation page to delete a lead
    # URL: /leads/1/delete/
    path('<int:pk>/delete/', views.lead_delete, name='lead_delete'),
]
