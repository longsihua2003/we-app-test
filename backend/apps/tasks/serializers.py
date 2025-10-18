"""
任务序列化器
"""
from rest_framework import serializers
from .models import JobTask
from apps.users.serializers import UserBriefSerializer
from apps.common.utils import get_city_name, mask_mobile


class TaskListSerializer(serializers.ModelSerializer):
    """任务列表序列化器"""
    
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    city_name = serializers.SerializerMethodField()
    publisher = UserBriefSerializer(read_only=True)
    
    class Meta:
        model = JobTask
        fields = [
            'id', 'title', 'category', 'category_display', 'tags',
            'city_code', 'city_name', 'address', 'description',
            'budget_min', 'budget_max', 'images', 'status', 'status_display',
            'publisher', 'create_time'
        ]
    
    def get_city_name(self, obj):
        return get_city_name(obj.city_code)


class TaskDetailSerializer(serializers.ModelSerializer):
    """任务详情序列化器"""
    
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    city_name = serializers.SerializerMethodField()
    publisher = UserBriefSerializer(read_only=True)
    taker = UserBriefSerializer(read_only=True)
    contact_mobile = serializers.SerializerMethodField()
    can_take = serializers.SerializerMethodField()
    can_contact = serializers.SerializerMethodField()
    
    class Meta:
        model = JobTask
        fields = '__all__'
    
    def get_city_name(self, obj):
        return get_city_name(obj.city_code)
    
    def get_contact_mobile(self, obj):
        """根据权限返回脱敏或完整手机号"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            if obj.can_contact_by(request.user):
                return obj.contact_mobile
        # 脱敏显示
        return mask_mobile(obj.contact_mobile)
    
    def get_can_take(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.can_be_taken_by(request.user)
        return False
    
    def get_can_contact(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.can_contact_by(request.user)
        return False


class TaskCreateSerializer(serializers.ModelSerializer):
    """任务创建序列化器"""
    
    class Meta:
        model = JobTask
        fields = [
            'title', 'category', 'tags', 'city_code', 'address',
            'latitude', 'longitude', 'description', 'budget_min',
            'budget_max', 'images', 'contact_name', 'contact_mobile'
        ]
    
    def validate_tags(self, value):
        """验证工种标签"""
        if not value or len(value) == 0:
            raise serializers.ValidationError('请至少选择一个工种')
        if len(value) > 10:
            raise serializers.ValidationError('工种标签不能超过10个')
        return value
    
    def validate_contact_mobile(self, value):
        """验证手机号"""
        import re
        if not re.match(r'^1[3-9]\d{9}$', value):
            raise serializers.ValidationError('手机号格式不正确')
        return value
    
    def validate(self, attrs):
        """验证预算"""
        budget_min = attrs.get('budget_min')
        budget_max = attrs.get('budget_max')
        
        if budget_min and budget_max and budget_min > budget_max:
            raise serializers.ValidationError('预算下限不能大于上限')
        
        return attrs
    
    def create(self, validated_data):
        validated_data['publisher'] = self.context['request'].user
        validated_data['creator'] = self.context['request'].user.nickname
        return super().create(validated_data)

