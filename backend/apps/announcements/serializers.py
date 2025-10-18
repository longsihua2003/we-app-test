"""
公告序列化器
"""
from rest_framework import serializers
from .models import Announcement


class AnnouncementListSerializer(serializers.ModelSerializer):
    """公告列表序列化器"""
    
    class Meta:
        model = Announcement
        fields = ['id', 'title', 'published_at']


class AnnouncementDetailSerializer(serializers.ModelSerializer):
    """公告详情序列化器"""
    
    class Meta:
        model = Announcement
        fields = ['id', 'title', 'content', 'published_at']

