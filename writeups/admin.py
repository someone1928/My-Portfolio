from django.contrib import admin
from .models import (
    WriteupCategory, Difficulty, OS, Tag, Writeup, WriteupImage
)


class WriteupImageInline(admin.TabularInline):
    model = WriteupImage
    extra = 1
    fields = ('image', 'caption', 'order')


@admin.register(WriteupCategory)
class WriteupCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'icon', 'color', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Difficulty)
class DifficultyAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color', 'order')
    list_editable = ('order',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(OS)
class OSAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'icon')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Writeup)
class WriteupAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'category', 'difficulty', 'os', 'is_published', 'is_featured', 'view_count', 'created_at')
    list_filter = ('is_published', 'is_featured', 'category', 'difficulty', 'os', 'tags', 'created_at')
    list_editable = ('is_featured', 'is_published')
    search_fields = ('title', 'summary', 'content', 'machine_name')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('view_count', 'created_at', 'updated_at', 'published_at')
    filter_horizontal = ('tags',)
    inlines = [WriteupImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'difficulty', 'os', 'tags')
        }),
        ('Content', {
            'fields': ('summary', 'content')
        }),
        ('Machine Details', {
            'fields': ('machine_name', 'ip_address', 'release_date', 'retired_date', 'points'),
            'classes': ('collapse',)
        }),
        ('Links', {
            'fields': ('htb_url', 'github_url', 'download_url'),
            'classes': ('collapse',)
        }),
        ('Media', {
            'fields': ('featured_image',),
            'classes': ('collapse',)
        }),
        ('Status & Settings', {
            'fields': ('is_published', 'is_featured')
        }),
        ('Statistics', {
            'fields': ('view_count',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'published_at'),
            'classes': ('collapse',)
        }),
    )