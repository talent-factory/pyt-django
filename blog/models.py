from datetime import timezone

from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=30)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=128)
    categories = models.ManyToManyField("Category", related_name="posts")
    body = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    last_modified = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(blank=True, null=True)

    def publish(self):
        self.published_at = timezone.now()
        self.save()

    def __str__(self):
        return self.title


class Comment(models.Model):
    author = models.CharField(max_length=60)
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)
    post = models.ForeignKey("Post", on_delete=models.CASCADE)


class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    is_subscribed = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} Abonnement"


@receiver(post_save, sender=Post)
def send_new_post_notification(instance, created, **kwargs):
    if created:
        subject = f"Neuer Blogpost: {instance}"
        message = f"Lese den neuen Blogpost hier: {instance}"
        recipients = Subscription.objects.all().values_list('user__email', flat=True)
        send_mail(subject, message, 'info@talent-factory.ch', recipients)
