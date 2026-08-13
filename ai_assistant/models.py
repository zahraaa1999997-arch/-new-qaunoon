from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class ChatSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="chat_sessions", verbose_name="کاربر")
    title = models.CharField(max_length=255, default="گفتگوی جدید", verbose_name="عنوان گفتگو")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    class Meta:
        verbose_name = "نشست گفتگو"
        verbose_name_plural = "نشست‌های گفتگو"

    def __str__(self):
        return f"{self.user.username} - {self.title}"


class ChatMessage(models.Model):
    SENDER_CHOICES = (
        ('user', 'کاربر'),
        ('ai', 'هوش مصنوعی'),
    )

    session = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name="messages", verbose_name="نشست")
    sender = models.CharField(max_length=10, choices=SENDER_CHOICES, verbose_name="ارسال‌کننده")
    content = models.TextField(verbose_name="متن پیام")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="زمان ارسال")

    class Meta:
        verbose_name = "پیام گفتگو"
        verbose_name_plural = "پیام‌های گفتگو"
        ordering = ['created_at']

    def __str__(self):
        return f"{self.get_sender_display()}: {self.content[:30]}..."
