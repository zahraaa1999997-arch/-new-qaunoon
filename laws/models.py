from django.db import models

class Category(models.Model):
    title = models.CharField(max_length=255, verbose_name="عنوان قانون/دسته")
    slug = models.SlugField(unique=True, allow_unicode=True, verbose_name="شناسه متنی")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"

    def __str__(self):
        return self.title


class LawArticle(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="articles", verbose_name="قانون مربوطه")
    number = models.IntegerField(verbose_name="شماره ماده")
    title = models.CharField(max_length=300, blank=True, verbose_name="عنوان ماده")
    content = models.TextField(verbose_name="متن ماده")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "ماده قانونی"
        verbose_name_plural = "مواد قانونی"
        ordering = ['number']
        unique_together = ('category', 'number')

    def __str__(self):
        return f"ماده {self.number} - {self.category.title}"


class KatouzianNote(models.Model):
    article = models.OneToOneField(LawArticle, on_delete=models.CASCADE, related_name="katouzian_note", verbose_name="ماده مربوطه")
    note_text = models.TextField(verbose_name="نکته کاتوزیان")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "نکته دکتر کاتوزیان"
        verbose_name_plural = "نکات دکتر کاتوزیان"

    def __str__(self):
        return f"نکته ماده {self.article.number}"
