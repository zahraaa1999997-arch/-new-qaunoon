from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ChatSessionViewSet
from .web_views import chat_web_view

router = DefaultRouter()
router.register(r'chats', ChatSessionViewSet, basename='chats')

urlpatterns = [
    path('web/', chat_web_view, name='chat_web'),
    path('', include(router.urls)),
]
