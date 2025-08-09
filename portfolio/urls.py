from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('', index_view, name='home-page'),
    path('about/', about_view, name='about-page'),
    path('contact/', contact_view, name='contact-page'),
    path('team/', team_view, name='team-page'),
    path('team/<slug:slug>/', team_detail_view, name='team-details'),
    path('sponsors/', sponsor_view, name='sponsor-page'),
    path('blog/', blog_view, name='blog-page'),
    path('blog/<slug:slug>/', blog_detail_view, name='blog_detail'),
    path('api/posts/', PostList.as_view(), name='post-list'),
    path('yaratuvchi/', yaratuvchi_view, name='yaratuvchi-page')
]
