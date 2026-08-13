from rest_framework import viewsets, filters
from .models import Category, LawArticle
from .serializers import CategorySerializer, LawArticleSerializer

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class LawArticleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LawArticle.objects.select_related('category', 'katouzian_note').all()
    serializer_class = LawArticleSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['number', 'title', 'content', 'katouzian_note__note_text']

    def get_queryset(self):
        queryset = super().get_queryset()
        category_slug = self.request.query_params.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        return queryset
