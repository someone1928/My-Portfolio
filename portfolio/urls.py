from django.urls import path
from django.views.generic import TemplateView

app_name = 'portfolio'

urlpatterns = [
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
]