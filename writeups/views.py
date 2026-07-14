from django.views.generic import ListView, DetailView
from django.db.models import Q, F
from .models import Writeup, WriteupCategory, Difficulty, OS, Tag


class WriteupListView(ListView):
    """List view for writeups with filtering and pagination."""
    model = Writeup
    template_name = 'writeups/list.html'
    context_object_name = 'writeups'
    paginate_by = 9
    
    def get_queryset(self):
        queryset = Writeup.objects.filter(
            is_published=True
        ).select_related('category', 'difficulty', 'os').prefetch_related('tags')
        
        # Category filter
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        # Difficulty filter
        difficulty_slug = self.request.GET.get('difficulty')
        if difficulty_slug:
            queryset = queryset.filter(difficulty__slug=difficulty_slug)
        
        # OS filter
        os_slug = self.request.GET.get('os')
        if os_slug:
            queryset = queryset.filter(os__slug=os_slug)
        
        # Tag filter
        tag_slug = self.request.GET.get('tag')
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug)
        
        # Search
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(summary__icontains=query) |
                Q(content__icontains=query)
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # All filter options
        context['categories'] = WriteupCategory.objects.filter(is_active=True)
        context['difficulties'] = Difficulty.objects.all()
        context['os_list'] = OS.objects.all()
        context['tags'] = Tag.objects.all()
        
        # Current filter values
        context['current_category'] = self.request.GET.get('category')
        context['current_difficulty'] = self.request.GET.get('difficulty')
        context['current_os'] = self.request.GET.get('os')
        context['current_tag'] = self.request.GET.get('tag')
        context['search_query'] = self.request.GET.get('q', '')
        
        # Helper objects for active filters display
        if context['current_category']:
            try:
                context['current_category_obj'] = WriteupCategory.objects.get(slug=context['current_category'])
            except WriteupCategory.DoesNotExist:
                pass
        
        if context['current_difficulty']:
            try:
                context['current_difficulty_obj'] = Difficulty.objects.get(slug=context['current_difficulty'])
            except Difficulty.DoesNotExist:
                pass
        
        if context['current_os']:
            try:
                context['current_os_obj'] = OS.objects.get(slug=context['current_os'])
            except OS.DoesNotExist:
                pass
        
        if context['current_tag']:
            try:
                context['current_tag_obj'] = Tag.objects.get(slug=context['current_tag'])
            except Tag.DoesNotExist:
                pass
        
        # Statistics
        context['stats'] = {
            'total': Writeup.objects.filter(is_published=True).count(),
            'linux': Writeup.objects.filter(is_published=True, os__name='Linux').count(),
            'windows': Writeup.objects.filter(is_published=True, os__name='Windows').count(),
            'ad': Writeup.objects.filter(is_published=True, category__name__icontains='active directory').count(),
        }
        return context


class WriteupDetailView(DetailView):
    """Detail view for a single writeup."""
    model = Writeup
    template_name = 'writeups/detail.html'
    context_object_name = 'writeup'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_queryset(self):
        return Writeup.objects.filter(is_published=True).select_related(
            'category', 'difficulty', 'os'
        ).prefetch_related('tags', 'images')
    
    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        # Increment view count
        Writeup.objects.filter(pk=self.object.pk).update(view_count=F('view_count') + 1)
        self.object.refresh_from_db()
        context = self.get_context_data(object=self.object)
        return self.render_to_response(context)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        writeup = self.object
        
        # Related writeups
        related = Writeup.objects.filter(is_published=True).exclude(pk=writeup.pk)
        
        if writeup.category:
            related = related.filter(category=writeup.category)
        elif writeup.difficulty:
            related = related.filter(difficulty=writeup.difficulty)
        elif writeup.os:
            related = related.filter(os=writeup.os)
        
        context['related_writeups'] = related.distinct()[:3]
        context['badges'] = writeup.get_badges()
        return context


class CategoryDetailView(DetailView):
    """View for a specific category of writeups."""
    model = WriteupCategory
    template_name = 'writeups/category.html'
    context_object_name = 'category'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = self.object
        context['writeups'] = Writeup.objects.filter(
            category=category, is_published=True
        ).select_related('difficulty', 'os').prefetch_related('tags')[:12]
        return context


class DifficultyDetailView(DetailView):
    """View for a specific difficulty of writeups."""
    model = Difficulty
    template_name = 'writeups/difficulty.html'
    context_object_name = 'difficulty'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        difficulty = self.object
        context['writeups'] = Writeup.objects.filter(
            difficulty=difficulty, is_published=True
        ).select_related('category', 'os').prefetch_related('tags')[:12]
        return context


class OSDetailView(DetailView):
    """View for a specific OS of writeups."""
    model = OS
    template_name = 'writeups/os.html'
    context_object_name = 'os'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        os = self.object
        context['writeups'] = Writeup.objects.filter(
            os=os, is_published=True
        ).select_related('category', 'difficulty').prefetch_related('tags')[:12]
        return context


class TagDetailView(DetailView):
    """View for a specific tag of writeups."""
    model = Tag
    template_name = 'writeups/tag.html'
    context_object_name = 'tag'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag = self.object
        context['writeups'] = Writeup.objects.filter(
            tags=tag, is_published=True
        ).select_related('category', 'difficulty', 'os').prefetch_related('tags')[:12]
        return context