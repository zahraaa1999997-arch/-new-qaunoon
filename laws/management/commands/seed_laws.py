import json
import os
from django.core.management.base import BaseCommand
from laws.models import Category, LawArticle, KatouzianNote

class Command(BaseCommand):
    help = 'وارد کردن قوانین و نکات کاتوزیان از فایل JSON'

    def add_arguments(self, parser):
        parser.add_argument('--file', type=str, default='data.json', help='مسیر فایل JSON')
        parser.add_argument('--category', type=str, default='قانون مدنی', help='عنوان دسته‌بندی قانون')

    def handle(self, *args, **options):
        file_path = options['file']
        category_title = options['category']

        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR(f'فایل {file_path} یافت نشد! لطفا آن را در پوشه اصلی قرار دهید.'))
            return

        category, _ = Category.objects.get_or_create(
            title=category_title,
            defaults={'slug': 'civil-law'}
        )

        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        imported_count = 0
        notes_count = 0

        for item in data:
            fields = item.get('fields', item)
            
            number = fields.get('article_number') or fields.get('number')
            content = fields.get('content') or fields.get('text')
            title = fields.get('summary', '')[:300] if fields.get('summary') else f"ماده {number}"
            katouzian_text = fields.get('katouzian_note') or fields.get('note')

            if not number or not content:
                continue

            article, created = LawArticle.objects.get_or_create(
                category=category,
                number=number,
                defaults={
                    'title': title,
                    'content': content
                }
            )

            if katouzian_text:
                KatouzianNote.objects.get_or_create(
                    article=article,
                    defaults={'note_text': katouzian_text}
                )
                notes_count += 1

            imported_count += 1

        self.stdout.write(self.style.SUCCESS(f'عملیات موفق: {imported_count} ماده قانونی و {notes_count} نکته کاتوزیان ثبت گردید.'))
