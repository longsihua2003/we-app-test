"""
公告后台管理
"""
from django.contrib import admin
from django.utils import timezone
from .models import Announcement


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'is_published', 'published_at', 'create_time']
    list_filter = ['is_published', 'published_at']
    search_fields = ['title', 'content']
    ordering = ['-create_time']
    
    actions = ['publish_announcements']
    
    def publish_announcements(self, request, queryset):
        queryset.update(is_published=True, published_at=timezone.now())
        self.message_user(request, '已发布选中的公告')
    publish_announcements.short_description = '发布公告'

