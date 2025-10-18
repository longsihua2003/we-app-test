"""
测试环境配置
"""
from .base import *

DEBUG = True

# 测试数据库使用SQLite
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 测试环境禁用密码验证
AUTH_PASSWORD_VALIDATORS = []

# 测试环境使用简单缓存
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    }
}

# 测试环境禁用Celery异步任务
CELERY_TASK_ALWAYS_EAGER = True
CELERY_TASK_EAGER_PROPAGATES = True

