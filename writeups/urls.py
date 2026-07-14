from django.urls import path
from .views import (
    WriteupListView,
    WriteupDetailView,
    CategoryDetailView,
    DifficultyDetailView,
    OSDetailView,
    TagDetailView,
)

app_name = 'writeups'

urlpatterns = [
    path('', WriteupListView.as_view(), name='list'),
    path('category/<slug:slug>/', CategoryDetailView.as_view(), name='category'),
    path('difficulty/<slug:slug>/', DifficultyDetailView.as_view(), name='difficulty'),
    path('os/<slug:slug>/', OSDetailView.as_view(), name='os'),
    path('tag/<slug:slug>/', TagDetailView.as_view(), name='tag'),
    path('<slug:slug>/', WriteupDetailView.as_view(), name='detail'),
]