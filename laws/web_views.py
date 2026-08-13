from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import LawArticle

def article_list_view(request):
    query = request.GET.get('q', '')
    articles = LawArticle.objects.select_related('category', 'katouzian_note').all()

    if query:
        articles = articles.filter(
            Q(number__icontains=query) |
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(katouzian_note__note_text__icontains=query)
        )

    return render(request, 'laws/article_list.html', {'articles': articles, 'query': query})

def article_detail_view(request, pk):
    article = get_object_or_404(LawArticle.objects.select_related('category', 'katouzian_note'), pk=pk)
    return render(request, 'laws/law_detail.html', {'article': article})
