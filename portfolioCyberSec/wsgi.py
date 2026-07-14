"""
WSGI config for portfolioCyberSec project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolioCyberSec.settings')

application = get_wsgi_application()