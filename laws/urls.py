from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, LawArticleViewSet
from .web_views import article_list_view, article_detail_view

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'articles', LawArticleViewSet)

urlpatterns = [
    path('web/', article_list_view, name='article_list_web'),
    path('web/<int:pk>/', article_detail_view, name='article_detail_web'),
    path('', include(router.urls)),
]
