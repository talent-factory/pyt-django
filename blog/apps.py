from django.apps import AppConfig
from django.core.signals import request_finished

from blog.signals import send_new_post_notification


class BlogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blog'

    def ready(self):
        request_finished.connect(send_new_post_notification)
