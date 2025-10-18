"""
门店序列化器
"""
from rest_framework import serializers
from .models import StoreProfile
from apps.users.serializers import UserBriefSerializer
from apps.common.utils import get_city_name, mask_mobile


class StoreListSerializer(serializers.ModelSerializer):
    """门店列表序列化器"""
    
    city_name = serializers.SerializerMethodField()
    cert_status_display = serializers.CharField(source='get_cert_status_display', read_only=True)
    
    class Meta:
        model = StoreProfile
        fields = [
            'id', 'name', 'city_code', 'city_name', 'intro', 'skills',
            'avatar', 'cert_status', 'cert_status_display', 
            'complaint_count', 'create_time'
        ]
    
    def get_city_name(self, obj):
        return get_city_name(obj.city_code)


class StoreDetailSerializer(serializers.ModelSerializer):
    """门店详情序列化器"""
    
    city_name = serializers.SerializerMethodField()
    cert_status_display = serializers.CharField(source='get_cert_status_display', read_only=True)
    owner = UserBriefSerializer(read_only=True)
    contact_mobile = serializers.SerializerMethodField()
    contact_wechat = serializers.SerializerMethodField()
    can_contact = serializers.SerializerMethodField()
    
    class Meta:
        model = StoreProfile
        fields = '__all__'
    
    def get_city_name(self, obj):
        return get_city_name(obj.city_code)
    
    def get_contact_mobile(self, obj):
        """根据权限返回联系方式"""
        request = self.context.get('request')
        if request and request.user.is_authenticated and self.get_can_contact(obj):
            return obj.contact_mobile
        return mask_mobile(obj.contact_mobile)
    
    def get_contact_wechat(self, obj):
        """根据权限返回微信号"""
        request = self.context.get('request')
        if request and request.user.is_authenticated and self.get_can_contact(obj):
            return obj.contact_wechat
        if obj.contact_wechat:
            return obj.contact_wechat[:3] + '***'
        return ''
    
    def get_can_contact(self, obj):
        """判断是否可以查看联系方式"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            # 所有者或已认证通过的门店可以被联系
            return request.user == obj.owner or obj.cert_status == 'approved'
        return False


class StoreCreateSerializer(serializers.ModelSerializer):
    """门店创建序列化器"""
    
    class Meta:
        model = StoreProfile
        fields = [
            'name', 'city_code', 'intro', 'skills', 'cert_images',
            'contact_mobile', 'contact_wechat', 'avatar'
        ]
    
    def validate_skills(self, value):
        if not value or len(value) == 0:
            raise serializers.ValidationError('请至少选择一个技能')
        return value
    
    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        validated_data['creator'] = self.context['request'].user.nickname
        return super().create(validated_data)

