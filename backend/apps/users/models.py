"""
用户模型
"""
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from apps.common.models import TimeStampedModel
from apps.common.constants import USER_ROLE_CHOICES, USER_ROLE_EMPLOYER


class UserManager(BaseUserManager):
    """自定义用户管理器"""
    
    def create_user(self, openid, password=None, **extra_fields):
        """创建普通用户"""
        if not openid:
            raise ValueError('必须提供openid')
        
        user = self.model(openid=openid, **extra_fields)
        if password:
            user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, openid, password=None, **extra_fields):
        """创建超级用户"""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('超级用户必须有 is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('超级用户必须有 is_superuser=True.')
        
        return self.create_user(openid, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin, TimeStampedModel):
    """用户模型"""
    
    openid = models.CharField('微信openid', max_length=64, unique=True)
    unionid = models.CharField('微信unionid', max_length=64, null=True, blank=True)
    mobile = models.CharField('手机号', max_length=11, unique=True, null=True, blank=True)
    nickname = models.CharField('昵称', max_length=50)
    avatar = models.CharField('头像URL', max_length=500, blank=True, default='')
    role = models.CharField('角色', max_length=20, choices=USER_ROLE_CHOICES, default=USER_ROLE_EMPLOYER)
    city_code = models.CharField('城市编码', max_length=20, blank=True, default='')
    is_verified = models.BooleanField('是否认证', default=False)
    is_active = models.BooleanField('是否激活', default=True)
    is_staff = models.BooleanField('是否员工', default=False)
    
    # 添加密码字段，用于Django admin登录
    password = models.CharField('密码', max_length=128, blank=True, default='')
    
    objects = UserManager()
    
    USERNAME_FIELD = 'openid'
    REQUIRED_FIELDS = []
    
    class Meta:
        db_table = 'users_user'
        verbose_name = '用户'
        verbose_name_plural = verbose_name
        indexes = [
            models.Index(fields=['mobile']),
            models.Index(fields=['openid']),
        ]
    
    def __str__(self):
        return self.nickname or self.openid


class CallLog(TimeStampedModel):
    """拨号记录"""
    
    SOURCE_CHOICES = [
        ('task', '任务'),
        ('store', '门店'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='call_logs', verbose_name='拨打人')
    callee = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='received_calls', verbose_name='被叫人')
    mobile = models.CharField('拨打号码', max_length=11)
    source_type = models.CharField('来源类型', max_length=20, choices=SOURCE_CHOICES)
    source_id = models.BigIntegerField('来源ID')
    
    class Meta:
        db_table = 'users_calllog'
        verbose_name = '拨号记录'
        verbose_name_plural = verbose_name
        ordering = ['-create_time']
        indexes = [
            models.Index(fields=['user', '-create_time']),
        ]
    
    def __str__(self):
        return f'{self.user.nickname} -> {self.mobile}'

