from django.urls import path
from .views import (
    ProjectListView,
    ProjectDetailView,
    FeaturedProjectsView,
    CategoryDetailView,
)

app_name = 'projects'

urlpatterns = [
    path('', ProjectListView.as_view(), name='list'),
    path('category/<slug:slug>/', CategoryDetailView.as_view(), name='category'),
    path('<slug:slug>/', ProjectDetailView.as_view(), name='detail'),
    path('featured/', FeaturedProjectsView.as_view(), name='featured'),
]