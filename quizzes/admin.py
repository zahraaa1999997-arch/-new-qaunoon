from django.contrib import admin
from .models import Quiz, Question, Flashcard, Summary, ExamTip


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'question_count', 'duration_minutes', 'negative_marking', 'random_questions', 'created_at')
    list_filter = ('negative_marking', 'random_questions')


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'quiz', 'article', 'correct_option')
    list_filter = ('quiz', 'correct_option')
    search_fields = ('text', 'explanation')


@admin.register(Flashcard)
class FlashcardAdmin(admin.ModelAdmin):
    list_display = ('front_text', 'article', 'created_at')
    search_fields = ('front_text', 'back_text')


@admin.register(Summary)
class SummaryAdmin(admin.ModelAdmin):
    list_display = ('title', 'article', 'created_at')
    search_fields = ('title', 'summary_text')


@admin.register(ExamTip)
class ExamTipAdmin(admin.ModelAdmin):
    list_display = ('title', 'article', 'priority', 'created_at')
    list_filter = ('priority',)
    search_fields = ('title', 'text')
