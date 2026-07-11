from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.contrib.auth import logout
from .forms import UserRegisterForm
from django.contrib.auth.decorators import login_required
from posts.models import Post

def home(request):
    return render(request, 'users/home.html')

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            print(form.errors)
    else:
        form = UserRegisterForm()

    return render(request, 'users/register.html', {'form': form})

def logout_user(request):
    logout(request)
    return redirect('home')
@login_required
def profile(request):
    posts = Post.objects.filter(user=request.user).order_by('-created_at')

    return render(request, "users/profile.html", {
        "posts": posts
    })