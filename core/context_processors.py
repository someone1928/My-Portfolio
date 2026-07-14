"""
Context processors for the portfolio project.
"""

def site_settings(request):
    """
    Add site settings to all templates.
    """
    from django.conf import settings
    return {
        'SITE_NAME': getattr(settings, 'SITE_NAME', 'The Watching Owl Portfolio'),
        'SITE_AUTHOR': getattr(settings, 'SITE_AUTHOR', 'Animesh Acharya'),
        'SITE_DESCRIPTION': getattr(settings, 'SITE_DESCRIPTION', 'Cybersecurity Portfolio'),
        'SITE_URL': getattr(settings, 'SITE_URL', request.build_absolute_uri('/')),
        'SOCIAL_LINKS': getattr(settings, 'SOCIAL_LINKS', {}),
        'CONTACT_EMAIL': getattr(settings, 'CONTACT_EMAIL', ''),
        'GITHUB_URL': getattr(settings, 'GITHUB_URL', ''),
        'LINKEDIN_URL': getattr(settings, 'LINKEDIN_URL', ''),
    }