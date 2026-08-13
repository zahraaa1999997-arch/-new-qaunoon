from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
import random

User = get_user_model()

class OTPCode(models.Model):
    phone_number = models.CharField(max_length=11, verbose_name="شماره موبایل")
    code = models.CharField(max_length=5, verbose_name="کد تایید")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="زمان ایجاد")

    class Meta:
        verbose_name = "کد OTP"
        verbose_name_plural = "کدهای OTP"

    def is_valid(self):
        # کد تایید تا ۲ دقیقه اعتبار دارد
        return (timezone.now() - self.created_at).total_seconds() < 120

    @classmethod
    def generate_code(cls, phone_number):
        # حذف کدهای قدیمی این شماره
        cls.objects.filter(phone_number=phone_number).delete()
        
        # تولید کد ۵ رقمی تصادفی
        code = str(random.randint(10000, 99999))
        return cls.objects.create(phone_number=phone_number, code=code)

    def __str__(self):
        return f"{self.phone_number} - {self.code}"
