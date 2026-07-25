"""Celery application for TransiGo async tasks (notifications, reports...)."""

import os

from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.dev')

app = Celery('transigo')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
