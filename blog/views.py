from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse

from blog.forms import PostForm
from blog.models import Post, Comment, Subscription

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
    return render(request, "blog/index.html", {"posts": posts})


@login_required
def blog_category(request, category):
    posts = Post.objects.filter(categories__name__contains=category).order_by("-created_at")
    context = {
        "category": category,
        "posts": posts,
    }
    return render(request, "blog/index.html", context)


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.save()
            form.save_m2m()  # Da ManyToManyRelation
            return redirect('blog_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.save()
            form.save_m2m()  # Da ManyToManyRelation
            return redirect('blog_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_edit.html', {'form': form})


@login_required
def manage_subscription(request):
    subscription, created = Subscription.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        subscription.is_subscribed = not subscription.is_subscribed
        subscription.save()
        return redirect(reverse('blog:index'))  # oder wo auch immer Sie den Benutzer hinleiten möchten

    context = {'subscription': subscription}
    return render(request, 'manage_subscription.html', context)
