import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'great_minds.settings')
app = Celery('great_minds')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()