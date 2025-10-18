"""
任务模型
"""
from django.db import models
from apps.common.models import TimeStampedModel
from apps.common.constants import TASK_STATUS_CHOICES, TASK_STATUS_OPEN, CATEGORY_CHOICES


class JobTask(TimeStampedModel):
    """任务模型"""
    
    title = models.CharField('标题', max_length=200)
    category = models.CharField('分类', max_length=50, choices=CATEGORY_CHOICES)
    tags = models.JSONField('工种标签', default=list)
    city_code = models.CharField('城市编码', max_length=20, db_index=True)
    address = models.CharField('详细地址', max_length=500, blank=True, default='')
    latitude = models.DecimalField('纬度', max_digits=10, decimal_places=7, null=True, blank=True)
    longitude = models.DecimalField('经度', max_digits=10, decimal_places=7, null=True, blank=True)
    description = models.TextField('任务描述')
    budget_min = models.DecimalField('预算下限', max_digits=10, decimal_places=2, null=True, blank=True)
    budget_max = models.DecimalField('预算上限', max_digits=10, decimal_places=2, null=True, blank=True)
    images = models.JSONField('图片', default=list, blank=True)
    contact_name = models.CharField('联系人', max_length=50)
    contact_mobile = models.CharField('联系电话', max_length=11)
    status = models.CharField('状态', max_length=20, choices=TASK_STATUS_CHOICES, default=TASK_STATUS_OPEN, db_index=True)
    publisher = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='published_tasks', verbose_name='发布者')
    taker = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='taken_tasks', verbose_name='接单者')
    taken_at = models.DateTimeField('接单时间', null=True, blank=True)
    
    class Meta:
        db_table = 'tasks_jobtask'
        verbose_name = '任务'
        verbose_name_plural = verbose_name
        ordering = ['-create_time']
        indexes = [
            models.Index(fields=['city_code', 'category']),
            models.Index(fields=['status', '-create_time']),
            models.Index(fields=['publisher']),
            models.Index(fields=['taker']),
        ]
    
    def __str__(self):
        return self.title
    
    def can_be_taken_by(self, user):
        """判断用户是否可以接单"""
        return (
            self.status == TASK_STATUS_OPEN and
            self.publisher != user and
            not self.taker and
            not self.deleted
        )
    
    def can_contact_by(self, user):
        """判断用户是否可以查看联系方式"""
        return (
            user == self.publisher or
            user == self.taker
        )

