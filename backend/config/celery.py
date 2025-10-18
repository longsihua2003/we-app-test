"""
Celery配置
"""
import os
from celery import Celery

# 设置默认Django settings模块
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.dev')

app = Celery('bangbangpeng')

# 使用Django settings配置Celery
app.config_from_object('django.conf:settings', namespace='CELERY')

# 自动发现所有已注册app中的tasks.py
app.autodiscover_tasks()


@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')

