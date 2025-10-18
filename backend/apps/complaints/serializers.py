"""
投诉序列化器
"""
from rest_framework import serializers
from .models import Complaint


class ComplaintSerializer(serializers.ModelSerializer):
    """投诉序列化器"""
    
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    target_type_display = serializers.CharField(source='get_target_type_display', read_only=True)
    
    class Meta:
        model = Complaint
        fields = [
            'id', 'target_type', 'target_type_display', 'target_id', 
            'reason', 'evidence_urls', 'status', 'status_display', 
            'result', 'create_time'
        ]
        read_only_fields = ['id', 'status', 'result', 'create_time']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        validated_data['creator'] = self.context['request'].user.nickname
        return super().create(validated_data)

