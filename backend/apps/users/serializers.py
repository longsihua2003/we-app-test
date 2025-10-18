"""
用户序列化器
"""
from rest_framework import serializers
from .models import User, CallLog
from apps.common.utils import get_city_name, mask_mobile


class UserBriefSerializer(serializers.ModelSerializer):
    """用户简要信息序列化器"""
    
    class Meta:
        model = User
        fields = ['id', 'nickname', 'avatar']


class UserSerializer(serializers.ModelSerializer):
    """用户详细信息序列化器"""
    
    city_name = serializers.SerializerMethodField()
    mobile_display = serializers.SerializerMethodField()
    role_display = serializers.CharField(source='get_role_display', read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id', 'nickname', 'avatar', 'mobile', 'mobile_display', 
            'role', 'role_display', 'city_code', 'city_name', 
            'is_verified', 'is_active', 'create_time', 'update_time'
        ]
        read_only_fields = ['id', 'is_verified', 'is_active', 'create_time', 'update_time']
    
    def get_city_name(self, obj):
        if obj.city_code:
            return get_city_name(obj.city_code)
        return ''
    
    def get_mobile_display(self, obj):
        if obj.mobile:
            return mask_mobile(obj.mobile)
        return ''


class UserUpdateSerializer(serializers.ModelSerializer):
    """用户更新序列化器"""
    
    class Meta:
        model = User
        fields = ['nickname', 'avatar', 'city_code']
    
    def validate_nickname(self, value):
        if not value or len(value.strip()) == 0:
            raise serializers.ValidationError('昵称不能为空')
        if len(value) > 50:
            raise serializers.ValidationError('昵称不能超过50个字符')
        return value.strip()
    
    def validate_city_code(self, value):
        if value:
            from apps.common.models import City
            if not City.objects.filter(code=value, is_active=True).exists():
                raise serializers.ValidationError('无效的城市编码')
        return value


class WeChatLoginSerializer(serializers.Serializer):
    """微信登录序列化器"""
    
    code = serializers.CharField(required=True, help_text='微信登录code')
    encrypted_data = serializers.CharField(required=False, allow_blank=True, help_text='加密数据')
    iv = serializers.CharField(required=False, allow_blank=True, help_text='加密向量')


class BindMobileSerializer(serializers.Serializer):
    """绑定手机号序列化器"""
    
    mobile = serializers.CharField(required=True, max_length=11)
    code = serializers.CharField(required=True, max_length=6, help_text='验证码')
    
    def validate_mobile(self, value):
        import re
        if not re.match(r'^1[3-9]\d{9}$', value):
            raise serializers.ValidationError('手机号格式不正确')
        return value


class CallLogSerializer(serializers.ModelSerializer):
    """拨号记录序列化器"""
    
    mobile_display = serializers.SerializerMethodField()
    source_title = serializers.SerializerMethodField()
    
    class Meta:
        model = CallLog
        fields = ['id', 'mobile_display', 'source_type', 'source_id', 'source_title', 'create_time']
        read_only_fields = ['id', 'create_time']
    
    def get_mobile_display(self, obj):
        return mask_mobile(obj.mobile)
    
    def get_source_title(self, obj):
        """获取来源标题"""
        if obj.source_type == 'task':
            from apps.tasks.models import JobTask
            try:
                task = JobTask.objects.get(id=obj.source_id)
                return task.title
            except JobTask.DoesNotExist:
                return ''
        elif obj.source_type == 'store':
            from apps.stores.models import StoreProfile
            try:
                store = StoreProfile.objects.get(id=obj.source_id)
                return store.name
            except StoreProfile.DoesNotExist:
                return ''
        return ''


class CallLogCreateSerializer(serializers.Serializer):
    """创建拨号记录序列化器"""
    
    mobile = serializers.CharField(required=True, max_length=11)
    source_type = serializers.ChoiceField(choices=['task', 'store'])
    source_id = serializers.IntegerField(required=True)

