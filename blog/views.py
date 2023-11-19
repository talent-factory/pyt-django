from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from blog.models import Post, Comment


@login_required
def blog_detail(request, pk):
    post = Post.objects.get(pk=pk)
    comments = Comment.objects.filter(post=post)
    context = {
        "post": post,
        "comments": comments,
    }

    return render(request, "blog/detail.html", context)


@login_required
def blog_index(request):
    posts = Post.objects.all()
    context = {
        "posts": posts,
    }
    return render(request, "blog/index.html", context)


@login_required
def blog_category(request, category):
    posts = Post.objects.filter(categories__name__contains=category).order_by("-created_at")
    context = {
        "category": category,
        "posts": posts,
    }
    return render(request, "blog/index.html", context)
