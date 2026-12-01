from django.apps import AppConfig
from django.db.models.signals import post_migrate


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        import accounts.signals
        from .signals import setup_groups

        post_migrate.connect(
            setup_groups,
            sender=self,
            dispatch_uid="setup_groups_accounts"
        )
