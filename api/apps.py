from django.apps import AppConfig


class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'api'

    def ready(self):
        # This will force the admin to recognize the user model
        from django.contrib import admin
        from .models import User
        admin.site.unregister(User)  # Unregister first if already registered
        admin.site.register(User)