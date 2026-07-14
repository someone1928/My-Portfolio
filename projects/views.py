from django.views.generic import ListView, DetailView
from django.db.models import Q, F
from .models import Project, ProjectCategory, ProjectTag


class ProjectListView(ListView):
    """List view for projects with filtering."""
    model = Project
    template_name = 'projects/list.html'
    context_object_name = 'projects'
    paginate_by = 9
    
    def get_queryset(self):
        queryset = Project.objects.filter(
            is_published=True
        ).select_related('category').prefetch_related('tags', 'links')
        
        # Category filter
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        # Tag filter
        tag_slug = self.request.GET.get('tag')
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug)
        
        # Status filter
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        # Search
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(short_description__icontains=query) |
                Q(description__icontains=query)
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ProjectCategory.objects.all()
        context['tags'] = ProjectTag.objects.all()
        context['status_choices'] = Project.STATUS_CHOICES
        context['current_category'] = self.request.GET.get('category')
        context['current_tag'] = self.request.GET.get('tag')
        context['current_status'] = self.request.GET.get('status')
        context['search_query'] = self.request.GET.get('q', '')
        return context


class ProjectDetailView(DetailView):
    """Detail view for a single project."""
    model = Project
    template_name = 'projects/detail.html'
    context_object_name = 'project'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return Project.objects.filter(is_published=True).select_related('category').prefetch_related(
            'tags', 'images', 'links'
        )
    
    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        # Increment view count
        Project.objects.filter(pk=self.object.pk).update(view_count=F('view_count') + 1)
        self.object.refresh_from_db()
        context = self.get_context_data(object=self.object)
        return self.render_to_response(context)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        project = self.object
        
        # Related projects
        related = Project.objects.filter(is_published=True).exclude(pk=project.pk)
        if project.category:
            related = related.filter(category=project.category)
        elif project.tags.exists():
            related = related.filter(tags__in=project.tags.all())
        
        context['related_projects'] = related.distinct()[:3]
        context['badges'] = project.get_badges()
        return context


class FeaturedProjectsView(ListView):
    """View for featured projects (used on homepage)."""
    model = Project
    template_name = 'partials/featured_projects.html'
    context_object_name = 'projects'
    
    def get_queryset(self):
        return Project.objects.filter(
            is_published=True, is_featured=True
        ).select_related('category').prefetch_related('tags')[:3]


class CategoryDetailView(DetailView):
    """View for projects in a specific category."""
    model = ProjectCategory
    template_name = 'projects/category.html'
    context_object_name = 'category'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['projects'] = Project.objects.filter(
            category=self.object, is_published=True
        ).select_related('category').prefetch_related('tags')
        return context