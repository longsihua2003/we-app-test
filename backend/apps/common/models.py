"""
公共模型基类
"""
from django.db import models
from django.utils import timezone


class TimeStampedModel(models.Model):
    """
    抽象基类，提供创建时间和更新时间字段
    符合规范：使用 creator、create_time、updater、update_time、deleted
    """
    creator = models.CharField('创建人', max_length=64, blank=True, default='')
    create_time = models.DateTimeField('创建时间', default=timezone.now)
    updater = models.CharField('更新人', max_length=64, blank=True, default='')
    update_time = models.DateTimeField('更新时间', auto_now=True)
    deleted = models.BooleanField('是否删除', default=False, db_index=True)

    class Meta:
        abstract = True

    def soft_delete(self):
        """软删除"""
        self.deleted = True
        self.save()


class Category(TimeStampedModel):
    """分类字典"""
    code = models.CharField('分类编码', max_length=50, unique=True)
    name = models.CharField('分类名称', max_length=100)
    sort_order = models.IntegerField('排序', default=0)
    is_active = models.BooleanField('是否激活', default=True)

    class Meta:
        db_table = 'common_category'
        verbose_name = '分类字典'
        verbose_name_plural = verbose_name
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.name


class JobTag(TimeStampedModel):
    """工种标签字典"""
    category_code = models.CharField('所属分类', max_length=50, db_index=True)
    code = models.CharField('标签编码', max_length=50, unique=True)
    name = models.CharField('标签名称', max_length=100)
    sort_order = models.IntegerField('排序', default=0)
    is_active = models.BooleanField('是否激活', default=True)

    class Meta:
        db_table = 'common_jobtag'
        verbose_name = '工种标签字典'
        verbose_name_plural = verbose_name
        ordering = ['category_code', 'sort_order', 'id']

    def __str__(self):
        return self.name


class City(TimeStampedModel):
    """城市字典"""
    code = models.CharField('城市编码', max_length=20, unique=True)
    name = models.CharField('城市名称', max_length=50)
    province = models.CharField('省份', max_length=50, db_index=True)
    is_hot = models.BooleanField('是否热门', default=False)
    sort_order = models.IntegerField('排序', default=0)
    is_active = models.BooleanField('是否激活', default=True)

    class Meta:
        db_table = 'common_city'
        verbose_name = '城市字典'
        verbose_name_plural = verbose_name
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.name

