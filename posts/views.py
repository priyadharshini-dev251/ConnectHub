from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import PostForm
from .models import Post
from comments.forms import CommentForm
from followers.models import Follow


@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('feed')
    else:
        form = PostForm()

    return render(request, "posts/create_post.html", {"form": form})


@login_required
def feed(request):
    posts = Post.objects.all().order_by('-created_at')
    form = CommentForm()

    followers_count = Follow.objects.filter(following=request.user).count()
    following_count = Follow.objects.filter(follower=request.user).count()

    return render(request, "posts/feed.html", {
        "posts": posts,
        "form": form,
        "followers_count": followers_count,
        "following_count": following_count,
    })


@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect('feed')