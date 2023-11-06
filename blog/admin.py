from django.contrib import admin
from .models import Category, Comment, Post


class CategoryAdmin(admin.ModelAdmin):
    pass


admin.site.register(Category, CategoryAdmin)
admin.site.register(Comment)
admin.site.register(Post)
