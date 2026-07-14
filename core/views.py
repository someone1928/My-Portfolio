from django.views.generic import TemplateView, ListView, DetailView, FormView
from django.contrib import messages
from django.urls import reverse_lazy
from django.core.mail import send_mail
from django.conf import settings
from django.db import models
from django.shortcuts import render
from django.http import HttpResponseNotFound, HttpResponseServerError
from django.template.loader import render_to_string

from projects.models import Project
from writeups.models import Writeup
from blog.models import BlogPost
from .forms import ContactForm


class HomeView(TemplateView):
    """Home page view with dynamic statistics."""
    template_name = 'index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Statistics
        context['stats'] = {
            'projects': Project.objects.filter(is_published=True).count(),
            'writeups': Writeup.objects.filter(is_published=True).count(),
            'machines': Writeup.objects.filter(is_published=True).exclude(machine_name='').exclude(machine_name__isnull=True).count(),
            'downloads': Project.objects.filter(is_published=True).aggregate(
                total=models.Sum('view_count')
            )['total'] or 0,
        }
        
        # Featured content
        context['featured_projects'] = Project.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category').prefetch_related('tags')[:3]
        
        context['featured_writeups'] = Writeup.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category', 'difficulty', 'os').prefetch_related('tags')[:3]
        
        context['featured_posts'] = BlogPost.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category').prefetch_related('tags')[:3]
        
        return context


class AboutView(TemplateView):
    """About page view."""
    template_name = 'about.html'


def handler404(request, exception):
    """Custom 404 error handler."""
    context = {'exception': exception}
    response = HttpResponseNotFound(
        render_to_string('404.html', context, request=request)
    )
    return response


def handler500(request):
    """Custom 500 error handler."""
    return HttpResponseServerError(
        render_to_string('500.html', request=request)
    )