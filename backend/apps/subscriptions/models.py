"""
订阅模型
"""
from django.db import models
from apps.common.models import TimeStampedModel


class Subscription(TimeStampedModel):
    """订阅模型"""
    
    user = models.OneToOneField('users.User', on_delete=models.CASCADE, related_name='subscription', verbose_name='用户')
    city_codes = models.JSONField('城市编码数组', default=list)
    categories = models.JSONField('分类数组', default=list)
    tags = models.JSONField('工种标签数组', default=list)
    is_active = models.BooleanField('是否激活', default=True)
    
    class Meta:
        db_table = 'subscriptions_subscription'
        verbose_name = '订阅'
        verbose_name_plural = verbose_name
        indexes = [
            models.Index(fields=['user']),
        ]
    
    def __str__(self):
        return f'{self.user.nickname}的订阅'

