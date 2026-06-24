from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)

    profile_image = models.ImageField(
        upload_to='profile_pics/',
        default='default.png'
    )

class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    image = models.ImageField(upload_to='posts/', blank=True, null=True)

    song = models.ForeignKey(
    'Song',
    on_delete=models.SET_NULL,
    null=True,
    blank=True
)
    created_at = models.DateTimeField(auto_now_add=True)
class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('user', 'post')


class Follow(models.Model):
    follower = models.ForeignKey(
        User,
        related_name="followers",
        on_delete=models.CASCADE
    )

    following = models.ForeignKey(
        User,
        related_name="following",
        on_delete=models.CASCADE
    )


class Song(models.Model):
    title = models.CharField(max_length=100)
    audio = models.FileField(upload_to='songs/')
        
    def __str__(self):
        return self.title