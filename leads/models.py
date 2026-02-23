"""
models.py - Database models for the Lead Management System.
This file defines the structure of our database tables.
Each class here becomes a table in the database.
"""

from django.db import models
from django.contrib.auth.models import User


class Lead(models.Model):
    """
    Lead model - stores information about each travel lead.
    A lead is a potential customer interested in a travel package.
    """

    # Status choices - these are the fixed options for lead status
    # Each tuple has (database_value, display_label)
    STATUS_CHOICES = [
        ('New', 'New'),
        ('Contacted', 'Contacted'),
        ('Quoted', 'Quoted'),
        ('Booked', 'Booked'),
        ('Lost', 'Lost'),
    ]

    # Lead fields
    name = models.CharField(max_length=200, help_text="Customer's full name")
    destination = models.CharField(max_length=200, help_text="Travel destination")
    budget = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Customer's budget in INR"
    )
    travel_date = models.DateField(help_text="Planned travel date")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='New',
        help_text="Current status of the lead"
    )

    # ForeignKey links each lead to a User (the travel agent)
    # If the agent is deleted, the lead stays but agent becomes NULL
    assigned_agent = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text="Agent assigned to this lead"
    )

    # Automatically set timestamps
    created_at = models.DateTimeField(auto_now_add=True)  # Set when created
    updated_at = models.DateTimeField(auto_now=True)      # Updated on every save

    def __str__(self):
        """This is what shows up when we print a Lead object."""
        return f"{self.name} - {self.destination} ({self.status})"

    class Meta:
        """Meta options for the Lead model."""
        ordering = ['-created_at']  # Newest leads first
