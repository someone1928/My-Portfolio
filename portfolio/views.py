from django.views.generic import TemplateView
from django.views.defaults import page_not_found, server_error
from django.conf import settings


class HomeView(TemplateView):
    """Homepage view."""
    template_name = 'index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get featured projects
        from projects.models import Project
        context['featured_projects'] = Project.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category').prefetch_related('tags')[:3]
        
        # Get featured writeups
        from writeups.models import Writeup
        context['featured_writeups'] = Writeup.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category', 'difficulty')[:3]
        
        # Get featured blog posts
        from blog.models import BlogPost
        context['featured_posts'] = BlogPost.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category').prefetch_related('tags')[:3]
        
        # Statistics
        context['stats'] = {
            'projects': Project.objects.filter(is_published=True).count(),
            'writeups': Writeup.objects.filter(is_published=True).count(),
            'machines': Writeup.objects.filter(is_published=True, os='Windows').count(),
            'downloads': Project.objects.filter(is_published=True).aggregate(
                total=models.Sum('download_count')
            )['total'] or 0,
        }
        
        # Typing animation texts
        context['typing_texts'] = [
            'Building secure applications...',
            'Enumerating targets...',
            'Creating HTB Machines...',
            'Learning Red Teaming...',
            'Publishing Writeups...',
            'Researching CVEs...',
        ]
        
        return context


def handler404(request, exception, template_name='404.html'):
    """Custom 404 handler."""
    response = page_not_found(request, exception, template_name=template_name)
    response.status_code = 404
    return response


def handler500(request, template_name='500.html'):
    """Custom 500 handler."""
    response = server_error(request, template_name=template_name)
    response.status_code = 500
    return response