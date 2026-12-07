from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Profile
from api.tasks import send_welcome_email


UserModel = get_user_model()


@receiver(post_save, sender=UserModel)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
        # send_welcome_email.delay(instance.email, instance.username)


@receiver(post_save, sender=UserModel)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'profile'):
        instance.profile.save()


def setup_groups(sender, **kwargs):
    Group = kwargs['apps'].get_model('auth', 'Group')
    Permission = kwargs['apps'].get_model('auth', 'Permission')
    ContentType = kwargs['apps'].get_model('contenttypes', 'ContentType')

    editors_group, _ = Group.objects.get_or_create(name='Editors')

    our_apps = ['encyclopedia', 'gallery']
    editor_perms = Permission.objects.filter(content_type__app_label__in=our_apps)
    editors_group.permissions.set(editor_perms)

    contributors_group, _ = Group.objects.get_or_create(name='Contributors')
    contributor_codenames = [
        'add_person', 'view_person',
        'add_work', 'view_work',
        'add_quote', 'view_quote',
        'add_influence', 'view_influence',
    ]
    contributor_perms = Permission.objects.filter(
        content_type__app_label__in=our_apps,
        codename__in=contributor_codenames
    )
    contributors_group.permissions.set(contributor_perms)

