from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Post, Subscription


@receiver(post_save, sender=Post)
def send_new_post_notification(sender, instance, created, **kwargs):
    if created:
        subject = f"Neuer Blogpost: {instance.title}"
        message = f"Lese den neuen Blogpost hier: {instance.get_absolute_url()}"
        recipients = Subscription.objects.all().values_list('user__email', flat=True)
        send_mail(subject, message, 'deine-email@gmail.com', recipients)
