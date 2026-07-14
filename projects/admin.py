from django.contrib import admin
from .models import ProjectCategory, ProjectTag, Project, ProjectImage, ProjectLink


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ('image', 'caption', 'order')


class ProjectLinkInline(admin.TabularInline):
    model = ProjectLink
    extra = 1
    fields = ('link_type', 'title', 'url', 'icon', 'order')


@admin.register(ProjectCategory)
class ProjectCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'icon', 'color_class', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(ProjectTag)
class ProjectTagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color_class')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'category', 'status', 'is_featured', 'is_published', 'view_count', 'created_at')
    list_filter = ('status', 'is_featured', 'is_published', 'category', 'tags', 'created_at')
    list_editable = ('is_featured', 'is_published', 'status')
    search_fields = ('title', 'short_description', 'description')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('view_count', 'created_at', 'updated_at', 'published_at')
    inlines = [ProjectImageInline, ProjectLinkInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'tags')
        }),
        ('Description', {
            'fields': ('short_description', 'description')
        }),
        ('Links', {
            'fields': ('github_url', 'demo_url', 'documentation_url'),
            'classes': ('collapse',)
        }),
        ('Media', {
            'fields': ('featured_image', 'thumbnail'),
            'classes': ('collapse',)
        }),
        ('Status & Settings', {
            'fields': ('status', 'is_featured', 'is_published')
        }),
        ('Timeline', {
            'fields': ('start_date', 'end_date'),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': ('view_count', 'stars_count', 'forks_count'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'published_at'),
            'classes': ('collapse',)
        }),
    )