import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'narix.settings')  # ⚠️ pas 'project.settings'

app = Celery('narix')

app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
