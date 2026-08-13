from django.contrib import admin
from .models import Category, LawArticle, KatouzianNote

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title',)

class KatouzianNoteInline(admin.StackedInline):
    model = KatouzianNote
    extra = 0

@admin.register(LawArticle)
class LawArticleAdmin(admin.ModelAdmin):
    list_display = ('number', 'title', 'category', 'has_katouzian_note')
    list_filter = ('category',)
    search_fields = ('number', 'title', 'content')
    inlines = [KatouzianNoteInline]

    def has_katouzian_note(self, obj):
        return hasattr(obj, 'katouzian_note')
    has_katouzian_note.boolean = True
    has_katouzian_note.short_description = "دارای نکته کاتوزیان"

@admin.register(KatouzianNote)
class KatouzianNoteAdmin(admin.ModelAdmin):
    list_display = ('article', 'created_at')
    search_fields = ('article__number', 'note_text')
