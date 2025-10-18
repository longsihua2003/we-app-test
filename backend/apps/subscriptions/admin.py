"""
订阅后台管理
"""
from django.contrib import admin
from .models import Subscription


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'is_active', 'create_time']
    list_filter = ['is_active', 'create_time']
    search_fields = ['user__nickname']
    ordering = ['-create_time']

