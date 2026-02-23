"""
views.py - Views for the Lead Management System.
Views handle what happens when a user visits a URL.
We are using function-based views to keep things simple.
Each view function takes a request and returns a response (usually an HTML page).
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count

from .models import Lead
from .forms import LeadForm, LeadFilterForm


# -------------------------------------------------------
# Dashboard View
# -------------------------------------------------------
@login_required  # User must be logged in to access this view
def dashboard(request):
    """
    Dashboard page - shows a summary of all leads.
    Displays count of leads by each status.
    """
    # Count total leads
    total_leads = Lead.objects.count()

    # Count leads for each status using a simple loop
    status_counts = {}
    for status_value, status_label in Lead.STATUS_CHOICES:
        count = Lead.objects.filter(status=status_value).count()
        status_counts[status_label] = count

    # Get the 5 most recent leads to show on dashboard
    recent_leads = Lead.objects.all()[:5]

    # Pass the data to the template
    context = {
        'total_leads': total_leads,
        'status_counts': status_counts,
        'recent_leads': recent_leads,
    }
    return render(request, 'leads/dashboard.html', context)


# -------------------------------------------------------
# Lead List View (Read - the "R" in CRUD)
# -------------------------------------------------------
@login_required
def lead_list(request):
    """
    Shows all leads in a table format.
    Also handles filtering by status and travel date.
    """
    # Start with all leads
    leads = Lead.objects.all()

    # Create the filter form with GET data (from the URL parameters)
    filter_form = LeadFilterForm(request.GET)

    # Apply filters if the form is valid
    if filter_form.is_valid():
        # Filter by status if a status was selected
        status = filter_form.cleaned_data.get('status')
        if status:
            leads = leads.filter(status=status)

        # Filter by travel date if a date was entered
        travel_date = filter_form.cleaned_data.get('travel_date')
        if travel_date:
            leads = leads.filter(travel_date=travel_date)

    context = {
        'leads': leads,
        'filter_form': filter_form,
    }
    return render(request, 'leads/lead_list.html', context)


# -------------------------------------------------------
# Lead Detail View (Read single lead)
# -------------------------------------------------------
@login_required
def lead_detail(request, pk):
    """
    Shows the full details of a single lead.
    pk = primary key (the ID of the lead in the database).
    get_object_or_404 returns the lead or shows a 404 error page.
    """
    lead = get_object_or_404(Lead, pk=pk)
    context = {'lead': lead}
    return render(request, 'leads/lead_detail.html', context)


# -------------------------------------------------------
# Lead Create View (Create - the "C" in CRUD)
# -------------------------------------------------------
@login_required
def lead_create(request):
    """
    Handles creating a new lead.
    GET request: shows an empty form.
    POST request: saves the form data to the database.
    """
    if request.method == 'POST':
        # Create a form with the submitted data
        form = LeadForm(request.POST)
        if form.is_valid():
            # Save the lead to the database
            form.save()
            # Show a success message
            messages.success(request, 'Lead created successfully!')
            # Redirect to the lead list page
            return redirect('lead_list')
    else:
        # Show an empty form for GET request
        form = LeadForm()

    context = {'form': form, 'title': 'Create New Lead'}
    return render(request, 'leads/lead_form.html', context)


# -------------------------------------------------------
# Lead Update View (Update - the "U" in CRUD)
# -------------------------------------------------------
@login_required
def lead_update(request, pk):
    """
    Handles updating an existing lead.
    GET request: shows the form filled with current lead data.
    POST request: updates the lead in the database.
    """
    # Get the lead we want to update
    lead = get_object_or_404(Lead, pk=pk)

    if request.method == 'POST':
        # Create a form with submitted data AND the existing lead instance
        form = LeadForm(request.POST, instance=lead)
        if form.is_valid():
            form.save()
            messages.success(request, 'Lead updated successfully!')
            return redirect('lead_detail', pk=lead.pk)
    else:
        # Show form pre-filled with existing lead data
        form = LeadForm(instance=lead)

    context = {'form': form, 'title': 'Update Lead'}
    return render(request, 'leads/lead_form.html', context)


# -------------------------------------------------------
# Lead Delete View (Delete - the "D" in CRUD)
# -------------------------------------------------------
@login_required
def lead_delete(request, pk):
    """
    Handles deleting a lead.
    GET request: shows a confirmation page.
    POST request: actually deletes the lead.
    """
    lead = get_object_or_404(Lead, pk=pk)

    if request.method == 'POST':
        # Delete the lead from the database
        lead.delete()
        messages.success(request, 'Lead deleted successfully!')
        return redirect('lead_list')

    context = {'lead': lead}
    return render(request, 'leads/lead_delete.html', context)
