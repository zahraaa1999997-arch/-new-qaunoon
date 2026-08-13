from django.db import models
from laws.models import LawArticle


class Quiz(models.Model):
    title = models.CharField(max_length=255, verbose_name="عنوان آزمون")
    description = models.TextField(blank=True, null=True, verbose_name="توضیحات")
    duration_minutes = models.PositiveIntegerField(default=15, verbose_name="مدت آزمون (دقیقه)")
    negative_marking = models.BooleanField(default=True, verbose_name="نمره منفی")
    negative_ratio = models.PositiveSmallIntegerField(default=3, verbose_name="نسبت نمره منفی")
    random_questions = models.BooleanField(default=False, verbose_name="انتخاب تصادفی سوالات")
    question_count = models.PositiveIntegerField(default=30, verbose_name="تعداد سوالات آزمون")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions', null=True, blank=True)
    article = models.ForeignKey(LawArticle, on_delete=models.SET_NULL, null=True, blank=True, related_name='questions')
    text = models.TextField(verbose_name="متن تست")
    option_1 = models.CharField(max_length=255, verbose_name="گزینه ۱")
    option_2 = models.CharField(max_length=255, verbose_name="گزینه ۲")
    option_3 = models.CharField(max_length=255, verbose_name="گزینه ۳")
    option_4 = models.CharField(max_length=255, verbose_name="گزینه ۴")
    correct_option = models.PositiveSmallIntegerField(
        choices=[(1, 'گزینه ۱'), (2, 'گزینه ۲'), (3, 'گزینه ۳'), (4, 'گزینه ۴')],
        verbose_name="گزینه صحیح"
    )
    explanation = models.TextField(blank=True, null=True, verbose_name="پاسخ تشریحی")

    def __str__(self):
        return self.text[:50]


class Flashcard(models.Model):
    article = models.ForeignKey(LawArticle, on_delete=models.CASCADE, related_name='flashcards', null=True, blank=True)
    front_text = models.TextField(verbose_name="روی کارت (سوال/مفهوم)")
    back_text = models.TextField(verbose_name="پشت کارت (پاسخ/نکته)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.front_text[:50]


class Summary(models.Model):
    article = models.ForeignKey(LawArticle, on_delete=models.CASCADE, related_name='summaries', null=True, blank=True)
    title = models.CharField(max_length=255, verbose_name="عنوان خلاصه")
    summary_text = models.TextField(verbose_name="متن خلاصه")
    key_points = models.JSONField(default=list, blank=True, verbose_name="نکات کلیدی")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ExamTip(models.Model):
    article = models.ForeignKey(LawArticle, on_delete=models.CASCADE, related_name='exam_tips', null=True, blank=True)
    title = models.CharField(max_length=255, verbose_name="عنوان نکته آزمونی")
    text = models.TextField(verbose_name="متن نکته")
    priority = models.CharField(max_length=20, default="medium", verbose_name="اولویت")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
