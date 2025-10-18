"""
门店模型
"""
from django.db import models
from apps.common.models import TimeStampedModel
from apps.common.constants import CERT_STATUS_CHOICES, CERT_STATUS_PENDING


class StoreProfile(TimeStampedModel):
    """门店/师傅资料"""
    
    owner = models.OneToOneField('users.User', on_delete=models.CASCADE, related_name='store_profile', verbose_name='所有者')
    name = models.CharField('门店/师傅名称', max_length=100)
    city_code = models.CharField('城市编码', max_length=20, db_index=True)
    intro = models.TextField('简介', blank=True, default='')
    skills = models.JSONField('技能标签', default=list)
    cert_status = models.CharField('认证状态', max_length=20, choices=CERT_STATUS_CHOICES, default=CERT_STATUS_PENDING, db_index=True)
    cert_images = models.JSONField('认证图片', default=list, blank=True)
    contact_mobile = models.CharField('联系电话', max_length=11)
    contact_wechat = models.CharField('微信号', max_length=50, blank=True, default='')
    avatar = models.CharField('头像', max_length=500, blank=True, default='')
    complaint_count = models.IntegerField('投诉次数', default=0)
    
    class Meta:
        db_table = 'stores_storeprofile'
        verbose_name = '门店资料'
        verbose_name_plural = verbose_name
        ordering = ['-create_time']
        indexes = [
            models.Index(fields=['city_code']),
            models.Index(fields=['cert_status']),
        ]
    
    def __str__(self):
        return self.name

