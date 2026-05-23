from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        from django.contrib.auth.models import Group
        
        # Create required groups on app startup
        groups = ['Admin', 'Teacher', 'Student']
        for group_name in groups:
            Group.objects.get_or_create(name=group_name)

