"""
门店后台管理
"""
from django.contrib import admin
from .models import StoreProfile


@admin.register(StoreProfile)
class StoreProfileAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'owner', 'city_code', 'cert_status', 'complaint_count', 'create_time']
    list_filter = ['cert_status', 'create_time']
    search_fields = ['name', 'intro', 'contact_mobile']
    ordering = ['-create_time']
    
    actions = ['approve_certification', 'reject_certification']
    
    def approve_certification(self, request, queryset):
        queryset.update(cert_status='approved')
        self.message_user(request, '已批准选中的认证申请')
    approve_certification.short_description = '批准认证'
    
    def reject_certification(self, request, queryset):
        queryset.update(cert_status='rejected')
        self.message_user(request, '已拒绝选中的认证申请')
    reject_certification.short_description = '拒绝认证'

