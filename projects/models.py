from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class ProjectCategory(models.Model):
    """Categories for projects."""
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Bootstrap icon class")
    color_class = models.CharField(max_length=50, blank=True, help_text="Bootstrap badge class")
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = 'Project Category'
        verbose_name_plural = 'Project Categories'
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class ProjectTag(models.Model):
    """Tags for projects (technologies, tools, etc.)."""
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    color_class = models.CharField(max_length=50, default='bg-secondary')
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Project(models.Model):
    """Main project model."""
    STATUS_CHOICES = [
        ('planning', 'Planning'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('archived', 'Archived'),
        ('on_hold', 'On Hold'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    short_description = models.TextField(max_length=300, help_text="Brief description for cards")
    description = models.TextField(help_text="Full project description (Markdown supported)")
    
    # Categorization
    category = models.ForeignKey(
        ProjectCategory, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='projects'
    )
    tags = models.ManyToManyField(ProjectTag, blank=True, related_name='projects')
    
    # Links
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    documentation_url = models.URLField(blank=True)
    
    # Media
    featured_image = models.ImageField(upload_to='projects/featured/', blank=True, null=True)
    thumbnail = models.ImageField(upload_to='projects/thumbs/', blank=True, null=True)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planning')
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    
    # Metrics
    stars_count = models.PositiveIntegerField(default=0)
    forks_count = models.PositiveIntegerField(default=0)
    view_count = models.PositiveIntegerField(default=0)
    
    # Timeline
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-is_featured', '-published_at', '-created_at']
        indexes = [
            models.Index(fields=['-is_published', '-is_featured']),
            models.Index(fields=['slug']),
        ]
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('projects:detail', kwargs={'slug': self.slug})
    
    def get_badges(self):
        """Return list of badge tuples (label, color_class)."""
        badges = []
        if self.category:
            badges.append((self.category.name, self.category.color_class or 'bg-primary'))
        for tag in self.tags.all():
            badges.append((tag.name, tag.color_class))
        return badges


class ProjectImage(models.Model):
    """Additional images for project gallery."""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='projects/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.project.title} - Image {self.order}"


class ProjectLink(models.Model):
    """Additional links for a project."""
    LINK_TYPES = [
        ('github', 'GitHub'),
        ('demo', 'Live Demo'),
        ('docs', 'Documentation'),
        ('video', 'Video'),
        ('article', 'Article'),
        ('other', 'Other'),
    ]
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='links')
    link_type = models.CharField(max_length=20, choices=LINK_TYPES, default='other')
    title = models.CharField(max_length=100)
    url = models.URLField()
    icon = models.CharField(max_length=50, blank=True, help_text="Bootstrap icon class")
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.project.title} - {self.get_link_type_display()}"