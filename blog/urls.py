from django.conf import settings
# urls.py for development environment

from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
    path("", views.blog_index, name="blog_index"),
    path("post/<int:pk>/", views.blog_detail, name="blog_detail"),
    path('post/new/', views.post_create, name='post_create'),
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    path("category/<category>/", views.blog_category, name="blog_category"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
