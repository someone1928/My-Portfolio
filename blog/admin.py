from django.contrib import admin
from .models import BlogCategory, Tag, BlogPost, BlogComment


class BlogCommentInline(admin.TabularInline):
    model = BlogComment
    extra = 0
    readonly_fields = ('author_name', 'author_email', 'content', 'created_at')
    fields = ('author_name', 'author_email', 'content', 'is_approved', 'created_at')
    can_delete = True


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color_class', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'category', 'is_published', 'is_featured', 'is_draft', 'view_count', 'published_at', 'created_at')
    list_filter = ('is_published', 'is_featured', 'is_draft', 'category', 'tags', 'created_at')
    list_editable = ('is_published', 'is_featured', 'is_draft')
    search_fields = ('title', 'excerpt', 'content')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('view_count', 'created_at', 'updated_at', 'published_at')
    filter_horizontal = ('tags',)
    inlines = [BlogCommentInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'tags')
        }),
        ('Content', {
            'fields': ('excerpt', 'content', 'featured_image')
        }),
        ('Status', {
            'fields': ('is_published', 'is_featured', 'is_draft')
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


@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'author_name', 'author_email', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'created_at')
    list_editable = ('is_approved',)
    search_fields = ('author_name', 'author_email', 'content')
    readonly_fields = ('post', 'author_name', 'author_email', 'content', 'created_at', 'updated_at')