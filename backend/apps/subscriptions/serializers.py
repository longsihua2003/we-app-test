"""
订阅序列化器
"""
from rest_framework import serializers
from .models import Subscription


class SubscriptionSerializer(serializers.ModelSerializer):
    """订阅序列化器"""
    
    class Meta:
        model = Subscription
        fields = ['id', 'user', 'city_codes', 'categories', 'tags', 'is_active', 'create_time', 'update_time']
        read_only_fields = ['id', 'user', 'create_time', 'update_time']

