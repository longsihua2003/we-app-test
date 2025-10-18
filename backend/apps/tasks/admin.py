"""
任务后台管理
"""
from django.contrib import admin
from .models import JobTask


@admin.register(JobTask)
class JobTaskAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'category', 'city_code', 'status', 'publisher', 'taker', 'create_time']
    list_filter = ['category', 'status', 'create_time']
    search_fields = ['title', 'description', 'contact_name', 'contact_mobile']
    ordering = ['-create_time']
    
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'category', 'tags', 'city_code', 'address', 'latitude', 'longitude')
        }),
        ('任务详情', {
            'fields': ('description', 'budget_min', 'budget_max', 'images')
        }),
        ('联系方式', {
            'fields': ('contact_name', 'contact_mobile')
        }),
        ('状态信息', {
            'fields': ('status', 'publisher', 'taker', 'taken_at')
        }),
        ('系统字段', {
            'fields': ('creator', 'create_time', 'updater', 'update_time', 'deleted')
        }),
    )
    
    readonly_fields = ['create_time', 'update_time', 'taken_at']

