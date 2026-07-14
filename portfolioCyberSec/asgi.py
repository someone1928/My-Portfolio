"""
ASGI config for portfolioCyberSec project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolioCyberSec.settings')

application = get_asgi_application()