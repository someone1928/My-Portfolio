from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.conf import settings


class WriteupCategory(models.Model):
    """Categories for writeups (HTB, CTF, VulnHub, etc.)."""
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Bootstrap icon class")
    color = models.CharField(max_length=20, blank=True, help_text="Bootstrap color class (e.g., 'primary', 'success')")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = 'Writeup Categories'
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('writeups:category', kwargs={'slug': self.slug})


class Difficulty(models.Model):
    """Difficulty levels for writeups."""
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
        ('insane', 'Insane'),
    ]
    
    name = models.CharField(max_length=20, unique=True, choices=DIFFICULTY_CHOICES)
    slug = models.SlugField(max_length=20, unique=True, blank=True)
    color = models.CharField(max_length=20, help_text="Bootstrap color class")
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name_plural = 'Difficulties'
        ordering = ['order']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class OS(models.Model):
    """Operating systems for writeups."""
    name = models.CharField(max_length=20, unique=True)
    slug = models.SlugField(max_length=20, unique=True, blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Bootstrap icon class (e.g., 'bi-windows', 'bi-ubuntu')")
    
    class Meta:
        verbose_name_plural = 'Operating Systems'
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Tag(models.Model):
    """Tags for writeups."""
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Writeup(models.Model):
    """Hack The Box / CTF writeup model."""
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    summary = models.TextField(max_length=300, help_text="Brief summary for cards")
    content = models.TextField(help_text="Full writeup content (Markdown supported)")
    
    # Categorization
    category = models.ForeignKey(
        WriteupCategory, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='writeups'
    )
    difficulty = models.ForeignKey(
        Difficulty, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='writeups'
    )
    os = models.ForeignKey(
        OS, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='writeups'
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name='writeups')
    
    # Machine info
    machine_name = models.CharField(max_length=100, blank=True, help_text="HTB machine name")
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    release_date = models.DateField(blank=True, null=True)
    retired_date = models.DateField(blank=True, null=True)
    points = models.PositiveIntegerField(blank=True, null=True, help_text="HTB points")
    
    # Links
    htb_url = models.URLField(blank=True, help_text="Link to HTB machine page")
    github_url = models.URLField(blank=True, help_text="Link to GitHub repo with scripts/exploits")
    download_url = models.URLField(blank=True, help_text="Download link for files")
    
    # Media
    featured_image = models.ImageField(upload_to='writeups/featured/', blank=True, null=True)
    
    # Status
    is_published = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    
    # Metrics
    view_count = models.PositiveIntegerField(default=0)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-is_featured', '-published_at', '-created_at']
        indexes = [
            models.Index(fields=['-is_published', '-is_featured']),
            models.Index(fields=['slug']),
            models.Index(fields=['category', 'difficulty']),
        ]
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if self.is_published and not self.published_at:
            from django.utils import timezone
            self.published_at = timezone.now()
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('writeups:detail', kwargs={'slug': self.slug})
    
    def get_tags_list(self):
        """Return list of tag names."""
        return [tag.name for tag in self.tags.all()]
    
    def get_badges(self):
        """Return list of badge tuples (label, color_class)."""
        badges = []
        if self.os:
            badges.append((self.os.name, self.os.icon))
        if self.difficulty:
            badges.append((self.difficulty.name, self.difficulty.color))
        if self.category:
            badges.append((self.category.name, self.category.color))
        return badges
    
    def increment_view_count(self):
        self.view_count += 1
        self.save(update_fields=['view_count'])


class WriteupImage(models.Model):
    """Additional images for writeup content."""
    writeup = models.ForeignKey(Writeup, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='writeups/images/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.writeup.title} - Image {self.order}"