"""
投诉模型
"""
from django.db import models
from apps.common.models import TimeStampedModel
from apps.common.constants import COMPLAINT_STATUS_CHOICES, COMPLAINT_STATUS_PENDING


class Complaint(TimeStampedModel):
    """投诉模型"""
    
    TARGET_TYPE_CHOICES = [
        ('task', '任务'),
        ('store', '门店'),
        ('user', '用户'),
    ]
    
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='complaints', verbose_name='投诉人')
    target_type = models.CharField('投诉对象类型', max_length=20, choices=TARGET_TYPE_CHOICES)
    target_id = models.BigIntegerField('投诉对象ID')
    reason = models.TextField('投诉原因')
    evidence_urls = models.JSONField('证据图片数组', default=list, blank=True)
    status = models.CharField('状态', max_length=20, choices=COMPLAINT_STATUS_CHOICES, default=COMPLAINT_STATUS_PENDING, db_index=True)
    result = models.TextField('处理结果', blank=True, default='')
    
    class Meta:
        db_table = 'complaints_complaint'
        verbose_name = '投诉'
        verbose_name_plural = verbose_name
        ordering = ['-create_time']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['target_type', 'target_id']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return f'{self.user.nickname}的投诉'

