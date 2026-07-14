from django.urls import path
from .views import BlogPostListView, BlogPostDetailView, FeaturedBlogPostsView

app_name = 'blog'

urlpatterns = [
    path('', BlogPostListView.as_view(), name='list'),
    path('<slug:slug>/', BlogPostDetailView.as_view(), name='detail'),
    path('featured/', FeaturedBlogPostsView.as_view(), name='featured'),
]