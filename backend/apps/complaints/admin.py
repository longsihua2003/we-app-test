"""
投诉后台管理
"""
from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'target_type', 'target_id', 'status', 'create_time']
    list_filter = ['target_type', 'status', 'create_time']
    search_fields = ['reason', 'user__nickname']
    ordering = ['-create_time']
    
    fieldsets = (
        ('基本信息', {
            'fields': ('user', 'target_type', 'target_id', 'reason', 'evidence_urls')
        }),
        ('处理信息', {
            'fields': ('status', 'result')
        }),
        ('系统字段', {
            'fields': ('creator', 'create_time', 'updater', 'update_time', 'deleted')
        }),
    )
    
    readonly_fields = ['create_time', 'update_time']

