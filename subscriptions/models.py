from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

User = get_user_model()

class Plan(models.Model):
    title = models.CharField(max_length=100, verbose_name="عنوان پلن")
    description = models.TextField(blank=True, verbose_name="توضیحات پلن")
    price = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="قیمت (تومان)")
    duration_days = models.IntegerField(verbose_name="مدت زمان (روز)")
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "پلن اشتراک"
        verbose_name_plural = "پلن‌های اشتراک"

    def __str__(self):
        return f"{self.title} - {self.price:,} تومان"


class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="subscriptions", verbose_name="کاربر")
    plan = models.ForeignKey(Plan, on_delete=models.SET_NULL, null=True, verbose_name="پلن انتخاب‌شده")
    start_date = models.DateTimeField(default=timezone.now, verbose_name="تاریخ شروع")
    end_date = models.DateTimeField(verbose_name="تاریخ انقضا")
    is_active = models.BooleanField(default=True, verbose_name="وضعیت اشتراک")

    class Meta:
        verbose_name = "اشتراک کاربر"
        verbose_name_plural = "اشتراک‌های کاربران"

    def is_valid(self):
        return self.is_active and self.end_date > timezone.now()

    def __str__(self):
        return f"اشتراک {self.user.username} - تا {self.end_date.strftime('%Y/%m/%d')}"


class Payment(models.Model):
    STATUS_CHOICES = (
        ('pending', 'در انتظار پرداخت'),
        ('success', 'موفق'),
        ('failed', 'ناموفق'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="payments", verbose_name="کاربر")
    plan = models.ForeignKey(Plan, on_delete=models.SET_NULL, null=True, verbose_name="پلن مربوطه")
    amount = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="مبلغ (تومان)")
    authority = models.CharField(max_length=255, unique=True, verbose_name="کد Authority درگاه")
    ref_id = models.CharField(max_length=255, blank=True, null=True, verbose_name="کد پیگیری تراکنش")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="وضعیت")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "تراکنش مالی"
        verbose_name_plural = "تراکنش‌های مالی"

    def __str__(self):
        return f"تراکنش {self.amount:,} - {self.user.username} ({self.get_status_display()})"
