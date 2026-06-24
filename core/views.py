from django.shortcuts import render, redirect
from .models import Post, Comment, Like
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from .models import Follow
from django.shortcuts import render, get_object_or_404
from .models import Post, Comment
from django.shortcuts import get_object_or_404, redirect
from .models import Post, Like
from django.shortcuts import redirect
from .models import Song



from django.contrib.auth.models import User

@login_required
def home(request):

    posts = Post.objects.all().order_by('-created_at')

    query = request.GET.get('q')

    users = []

    if query:
        users = User.objects.filter(
            username__icontains=query
        )

    return render(
        request,
        'home.html',
        {
            'posts': posts,
            'users': users,
        }
    )
from .models import Song

@login_required
def create_post(request):

    if request.method == "POST":

        content = request.POST.get("content")
        image = request.FILES.get("image")

        song_id = request.POST.get("song")

        print("Song ID:", song_id)  

        if song_id:
            selected_song = Song.objects.get(id=song_id)

        Post.objects.create(
            user=request.user,
            content=content,
            image=image,
            song=selected_song
        )

        return redirect('profile', user_id=request.user.id)

    songs = Song.objects.all()

    return render(
        request,
        'create_post.html',
        {'songs': songs}
    )

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    like, created = Like.objects.get_or_create(
        user=request.user,
        post=post
    )

    if not created:
        like.delete()   # unlike if already liked

    return redirect(request.META.get('HTTP_REFERER'))

@login_required

def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        text = request.POST.get('comment')

        if text:
            Comment.objects.create(
                user=request.user,
                post=post,
                text=text
            )

    return redirect(request.META.get('HTTP_REFERER'))
from .models import Follow
from django.contrib.auth.models import User

def follow_user(request, user_id):
    user_to_follow = User.objects.get(id=user_id)

    Follow.objects.get_or_create(
        follower=request.user,
        following=user_to_follow
    )

    return redirect('profile', user_id=user_id)


def unfollow_user(request, user_id):
    user_to_unfollow = User.objects.get(id=user_id)

    Follow.objects.filter(
        follower=request.user,
        following=user_to_unfollow
    ).delete()

    return redirect('profile', user_id=user_id)



def profile(request, user_id):
    profile_user = User.objects.get(id=user_id)

    posts = Post.objects.filter(
        user=profile_user
    ).order_by('-created_at')

    followers = Follow.objects.filter(
        following=profile_user
    ).count()

    following = Follow.objects.filter(
        follower=profile_user
    ).count()

    is_following = False

    if request.user.is_authenticated:
        is_following = Follow.objects.filter(
            follower=request.user,
            following=profile_user
        ).exists()

    context = {
        'profile_user': profile_user,
        'posts': posts,
        'followers': followers,
        'following': following,
        'is_following': is_following
    }

    return render(
        request,
        'profile.html',
        context
    )

from django.contrib.auth.models import User

def register_user(request):

    if request.method == "POST":

        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        if username == "":
            return render(request, "register.html",
                          {"error": "Username cannot be empty"})

        if password == "":
            return render(request, "register.html",
                          {"error": "Password cannot be empty"})

        if User.objects.filter(username=username).exists():
            return render(request, "register.html",
                          {"error": "Username already exists"})

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect("login")

    return render(request, "register.html")
def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        print("Username:", username)

        user = authenticate(
            request,
            username=username,
            password=password
        )

        print("User:", user)

        if user is not None:
            login(request, user)
            return redirect('/home/')

        return render(
            request,
            'login.html',
            {'error': 'Invalid username or password'}
        )

    return render(request, 'login.html')

def logout_user(request):
    logout(request)
    return redirect('login')




def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comment_set.all()

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments,
    })






@login_required
def comment_post(request, post_id):
    if request.method == "POST":
        post = Post.objects.get(id=post_id)

        Comment.objects.create(
            user=request.user,
            post=post,
            text=request.POST.get('text')
        )

    return redirect('post_detail', post_id=post.id)