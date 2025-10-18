"""
公告视图
"""
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import Announcement
from .serializers import AnnouncementListSerializer, AnnouncementDetailSerializer


class AnnouncementViewSet(viewsets.ReadOnlyModelViewSet):
    """公告视图集（只读）"""
    
    queryset = Announcement.objects.filter(is_published=True, deleted=False)
    permission_classes = [AllowAny]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return AnnouncementListSerializer
        return AnnouncementDetailSerializer

