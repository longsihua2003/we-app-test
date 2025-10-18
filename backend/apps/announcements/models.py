"""
公告模型
"""
from django.db import models
from apps.common.models import TimeStampedModel


class Announcement(TimeStampedModel):
    """公告模型"""
    
    title = models.CharField('标题', max_length=200)
    content = models.TextField('内容')
    is_published = models.BooleanField('是否发布', default=False)
    published_at = models.DateTimeField('发布时间', null=True, blank=True)
    
    class Meta:
        db_table = 'announcements_announcement'
        verbose_name = '公告'
        verbose_name_plural = verbose_name
        ordering = ['-published_at', '-create_time']
        indexes = [
            models.Index(fields=['is_published', '-published_at']),
        ]
    
    def __str__(self):
        return self.title

