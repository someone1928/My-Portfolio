from django.db import models
from django.conf import settings


class Skill(models.Model):
    """Model for skills displayed on the homepage."""
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=100, help_text="Bootstrap icon class (e.g., bi-terminal)")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.name


class Statistic(models.Model):
    """Model for dashboard statistics on homepage."""
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=50)
    icon = models.CharField(max_length=100, blank=True, help_text="Bootstrap icon class")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name_plural = 'Statistics'
    
    def __str__(self):
        return f"{self.label}: {self.value}"


class SocialLink(models.Model):
    """Model for social media links in footer."""
    name = models.CharField(max_length=50)
    url = models.URLField()
    icon = models.CharField(max_length=100, help_text="Bootstrap icon class")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.name


class SiteConfiguration(models.Model):
    """Singleton model for site-wide configuration."""
    site_name = models.CharField(max_length=100, default='Ani Cyber Portfolio')
    author = models.CharField(max_length=100, default='Animesh Acharya')
    version = models.CharField(max_length=20, default='1.0.0')
    copyright = models.CharField(max_length=100, default='© 2026 Animesh Acharya')
    default_theme = models.CharField(max_length=50, default='cyber-purple')
    bio = models.TextField(blank=True, default='Building secure systems. Learning offensive security. Sharing knowledge.')
    email = models.EmailField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Site Configuration'
        verbose_name_plural = 'Site Configuration'
    
    def __str__(self):
        return self.site_name
    
    @classmethod
    def get_instance(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj