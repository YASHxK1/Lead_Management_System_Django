"""
WSGI config for leadcrm project.
It exposes the WSGI callable as a module-level variable named 'application'.
This is used by the web server to serve our Django app.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'leadcrm.settings')

application = get_wsgi_application()
