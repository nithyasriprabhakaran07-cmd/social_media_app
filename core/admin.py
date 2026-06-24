from django.contrib import admin
from .models import Profile, Post, Comment, Like, Follow
from .models import Song

admin.site.register(Profile)
admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Like)
admin.site.register(Follow)
admin.site.register(Song)