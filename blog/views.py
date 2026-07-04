from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

from django.core.cache import cache
from django.shortcuts import render, redirect, get_object_or_404

from .forms import PostForm, CommentForm, RegisterForm
from .models import Post
from django.core.paginator import Paginator

from django.db.models import Q



def post_list(request):
    query = request.GET.get("q", "").strip()

    cache_key = f"posts_{query}"

    posts = cache.get(cache_key)

    if posts is None:
        posts = Post.objects.select_related("author").prefetch_related("tags")

        if query:
            posts = posts.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__name__icontains=query)
        ).distinct()

        posts = list(posts)

        cache.set(cache_key, posts, 300)

    paginator = Paginator(posts, 6)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(request, "post_list.html", {
        "page_obj": page_obj,
        "query": query,
    })



def post_detail(request, pk):

    post = get_object_or_404(Post, pk=pk)

    comment_form = CommentForm()

    return render(request, "post_detail.html", {
        "post": post,
        "comment_form": comment_form,
    })



@login_required
def post_create(request):

    if request.method == "POST":

        form = PostForm(request.POST)

        if form.is_valid():

            post = form.save(commit=False)

            post.author = request.user

            post.save()

            form.save_m2m()

            cache.clear()

            return redirect("post_detail", pk=post.pk)

    else:

        form = PostForm()

    return render(request, "post_form.html", {
        "form": form,
    })



@login_required
def post_edit(request, pk):

    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        return redirect("post_detail", pk=pk)

    if request.method == "POST":

        form = PostForm(request.POST, instance=post)

        if form.is_valid():

            form.save()

            cache.clear()

            return redirect("post_detail", pk=pk)

    else:

        form = PostForm(instance=post)

    return render(request, "post_form.html", {
        "form": form,
    })



@login_required
def post_delete(request, pk):

    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        return redirect("post_detail", pk=pk)

    if request.method == "POST":

        post.delete()

        cache.clear()

        return redirect("post_list")

    return render(request, "post_delete.html", {
        "post": post,
    })



@login_required
def add_comment(request, pk):

    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":

        form = CommentForm(request.POST)

        if form.is_valid():

            comment = form.save(commit=False)

            comment.post = post

            comment.author = request.user

            comment.save()

            return redirect("post_detail", pk=pk)

    return redirect("post_detail", pk=pk)


def logout_view(request):
    logout(request)
    return redirect('post_list')


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect("post_list")

    else:

        form = RegisterForm()

    return render(request, "register.html", {
        "form": form,
    })