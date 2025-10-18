"""
用户后台管理
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, CallLog


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['id', 'nickname', 'mobile', 'role', 'city_code', 'is_verified', 'is_active', 'create_time']
    list_filter = ['role', 'is_verified', 'is_active', 'create_time']
    search_fields = ['nickname', 'mobile', 'openid']
    ordering = ['-create_time']
    
    fieldsets = (
        ('基本信息', {'fields': ('openid', 'unionid', 'nickname', 'avatar', 'mobile')}),
        ('认证信息', {'fields': ('password',)}),
        ('角色与权限', {'fields': ('role', 'city_code', 'is_verified', 'is_active', 'is_staff', 'is_superuser')}),
        ('时间信息', {'fields': ('create_time', 'update_time')}),
    )
    
    readonly_fields = ['create_time', 'update_time']


@admin.register(CallLog)
class CallLogAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'mobile', 'source_type', 'source_id', 'create_time']
    list_filter = ['source_type', 'create_time']
    search_fields = ['mobile', 'user__nickname']
    ordering = ['-create_time']

