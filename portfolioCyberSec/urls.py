"""
URL configuration for portfolioCyberSec project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('secure-admin-panel-2026/', admin.site.urls),
    path('', include('core.urls', namespace='core')),
    path('projects/', include('projects.urls', namespace='projects')),
    path('writeups/', include('writeups.urls', namespace='writeups')),
    path('blog/', include('blog.urls', namespace='blog')),
    path('contact/', include('contact.urls', namespace='contact')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Custom error handlers
handler404 = 'core.views.handler404'
handler500 = 'core.views.handler500'