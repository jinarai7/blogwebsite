from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login as l,logout
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from .models import Post
from django.contrib import messages
from .forms import ProfileForm

# Create your views here.
def signup(request):
    errors={}
    if request.method=="POST":
        
        username=request.POST.get('username')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        
        if not username:
            errors['username']="Please insert username"
        if not password:
            errors['password']="Please insert password"
        if password!=confirm_password:
            errors['confirm']="Your password does not match"
        if not errors:
            user=User.objects.create_user(username=username,password=password)
            user.save()
            return redirect('login')
    return render(request,'blog/signup.html',{'errors':errors})

def login(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user is not None:
            l(request,user)
            return redirect('home')
        else:
            messages.error(request, "Incorrect Username/password")
 
    return render(request,'blog/login.html')

def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
        return redirect('login')

@login_required
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    paginator = Paginator(posts, 6)  # 5 posts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'blog/home.html', {'page_obj': page_obj})

@login_required
def create_post(request):
    if request.method == "POST":
        title = request.POST['title']
        image = request.FILES.get('image')
        content = request.POST['content']
        Post.objects.create(author=request.user, title=title, image=image, content=content)
        return redirect('home')
    return render(request, 'blog/create_post.html')

@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    if request.method == "POST":
        post.title = request.POST['title']
        post.content = request.POST['content']
        if 'image' in request.FILES:
            post.image = request.FILES['image']
        post.save()
        return redirect('home')
    return render(request, 'blog/edit_post.html', {'post': post})

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    post.delete()
    return redirect('home')

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)
    return redirect('home')

@login_required
def share_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    post.shares += 1
    post.save()
    return redirect('home')

@login_required
def edit_profile(request):
    profile = request.user.profile  # get the logged-in user's profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('home')  # redirect to home
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'blog/edit_profile.html', {'form': form})

@login_required
def profile_view(request):
    user = request.user
    return render(request, 'blog/home.html', {'user': user})