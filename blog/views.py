from django.views.generic import ListView, DetailView
from django.db.models import Q, F
from .models import BlogPost, BlogCategory, Tag


class BlogPostListView(ListView):
    """List view for blog posts with filtering and search."""
    model = BlogPost
    template_name = 'blog/list.html'
    context_object_name = 'posts'
    paginate_by = 6
    
    def get_queryset(self):
        queryset = BlogPost.objects.filter(
            is_published=True
        ).select_related('category').prefetch_related('tags')
        
        # Filter by category
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        # Filter by tag
        tag_slug = self.request.GET.get('tag')
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug)
        
        # Search
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(excerpt__icontains=query) |
                Q(content__icontains=query) |
                Q(tags__name__icontains=query)
            ).distinct()
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = BlogCategory.objects.filter(is_active=True)
        context['tags'] = Tag.objects.all()
        context['current_category'] = self.request.GET.get('category', '')
        context['current_tag'] = self.request.GET.get('tag', '')
        context['search_query'] = self.request.GET.get('q', '')
        # Featured posts for sidebar
        context['featured_posts'] = BlogPost.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category').prefetch_related('tags')[:3]
        return context


class BlogPostDetailView(DetailView):
    """Detail view for a single blog post."""
    model = BlogPost
    template_name = 'blog/detail.html'
    context_object_name = 'post'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True).select_related('category').prefetch_related('tags', 'comments')
    
    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        # Increment view count
        BlogPost.objects.filter(pk=self.object.pk).update(view_count=F('view_count') + 1)
        self.object.refresh_from_db()
        context = self.get_context_data(object=self.object)
        return self.render_to_response(context)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.object
        
        # Related posts
        related = BlogPost.objects.filter(is_published=True).exclude(pk=post.pk)
        if post.category:
            related = related.filter(category=post.category)
        elif post.tags.exists():
            related = related.filter(tags__in=post.tags.all())
        
        context['related_posts'] = related.distinct()[:3]
        context['comments'] = post.comments.filter(is_approved=True)
        return context


class FeaturedBlogPostsView(ListView):
    """View for featured blog posts (used on homepage)."""
    model = BlogPost
    template_name = 'partials/featured_blog_posts.html'
    context_object_name = 'posts'
    
    def get_queryset(self):
        return BlogPost.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category').prefetch_related('tags')[:3]