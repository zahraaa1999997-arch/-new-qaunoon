from rest_framework import serializers
from .models import Category, LawArticle, KatouzianNote

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'title', 'slug', 'description']


class KatouzianNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = KatouzianNote
        fields = ['id', 'note_text']


class LawArticleSerializer(serializers.ModelSerializer):
    katouzian_note = KatouzianNoteSerializer(read_only=True)
    category_title = serializers.CharField(source='category.title', read_only=True)

    class Meta:
        model = LawArticle
        fields = ['id', 'category', 'category_title', 'number', 'title', 'content', 'katouzian_note']
