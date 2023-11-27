from django.contrib import admin
from .models import Category, Post, Comment, Subscription


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_at', 'last_modified', 'published_at']
    list_filter = ['author', 'categories']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']
    search_fields = ['title', 'body']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'body', 'created_on', 'post']
    list_filter = ['created_on', 'post']
    date_hierarchy = 'created_on'
    ordering = ['-created_on']
    search_fields = ['body']


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['user']
