import json
import os

from django.core.management.base import BaseCommand

from laws.models import Category, LawArticle
from quizzes.models import Quiz, Question, Flashcard, Summary, ExamTip


class Command(BaseCommand):
    help = 'بارگذاری محتوای نمونه آزمونی از فایل‌های JSON جداگانه'

    def add_arguments(self, parser):
        parser.add_argument('--data-dir', type=str, default='data', help='پوشه فایل‌های JSON')

    def load_json(self, data_dir, filename):
        path = os.path.join(data_dir, filename)
        if not os.path.exists(path):
            self.stdout.write(self.style.ERROR(f'فایل {path} یافت نشد.'))
            return []
        with open(path, 'r', encoding='utf-8') as file:
            return json.load(file)

    def handle(self, *args, **options):
        data_dir = options['data_dir']

        law_items = self.load_json(data_dir, 'law_articles_examples.json')
        flashcard_items = self.load_json(data_dir, 'flashcards_examples.json')
        summary_items = self.load_json(data_dir, 'summaries_examples.json')
        tip_items = self.load_json(data_dir, 'exam_tips_examples.json')
        question_items = self.load_json(data_dir, 'questions_examples.json')

        category, _ = Category.objects.get_or_create(
            slug='civil-law',
            defaults={
                'title': 'قانون مدنی',
                'description': 'نمونه محتوای آموزشی قانون مدنی برای توسعه و تست سامانه'
            }
        )
        if category.title != 'قانون مدنی':
            category.title = 'قانون مدنی'
            category.save(update_fields=['title'])

        articles = {}
        for item in law_items:
            article, _ = LawArticle.objects.update_or_create(
                category=category,
                number=item['number'],
                defaults={
                    'title': item.get('title', f"ماده {item['number']}"),
                    'content': item['content'],
                }
            )
            articles[item['number']] = article

        for item in flashcard_items:
            article = articles.get(item.get('article_number'))
            if article is None:
                continue
            Flashcard.objects.update_or_create(
                article=article,
                front_text=item['front_text'],
                defaults={'back_text': item['back_text']}
            )

        for item in summary_items:
            article = articles.get(item.get('article_number'))
            if article is None:
                continue
            Summary.objects.update_or_create(
                article=article,
                title=item['title'],
                defaults={
                    'summary_text': item['summary_text'],
                    'key_points': item.get('key_points', []),
                }
            )

        for item in tip_items:
            article = articles.get(item.get('article_number'))
            if article is None:
                continue
            ExamTip.objects.update_or_create(
                article=article,
                title=item['title'],
                defaults={
                    'text': item['text'],
                    'priority': item.get('priority', 'medium'),
                }
            )

        quiz, _ = Quiz.objects.get_or_create(
            title='آزمون آزمایشی وکالت - نمونه',
            defaults={
                'description': 'نمونه آزمون چهارگزینه‌ای تصادفی با نمره منفی؛ هر پاسخ صحیح +۱، هر پاسخ غلط -۱/۳ و پاسخ سفید ۰.',
                'duration_minutes': 30,
                'negative_marking': True,
                'negative_ratio': 3,
                'random_questions': True,
                'question_count': 30,
            }
        )
        quiz.description = 'نمونه آزمون چهارگزینه‌ای تصادفی با نمره منفی؛ هر پاسخ صحیح +۱، هر پاسخ غلط -۱/۳ و پاسخ سفید ۰.'
        quiz.duration_minutes = 30
        quiz.negative_marking = True
        quiz.negative_ratio = 3
        quiz.random_questions = True
        quiz.question_count = 30
        quiz.save()

        for item in question_items:
            article = articles.get(item.get('article_number'))
            if article is None:
                continue
            Question.objects.update_or_create(
                quiz=quiz,
                text=item['text'],
                defaults={
                    'article': article,
                    'option_1': item['option_1'],
                    'option_2': item['option_2'],
                    'option_3': item['option_3'],
                    'option_4': item['option_4'],
                    'correct_option': item['correct_option'],
                    'explanation': item.get('explanation', ''),
                }
            )

        self.stdout.write(self.style.SUCCESS(
            f'محتوای نمونه بارگذاری شد: {len(law_items)} ماده، '
            f'{len(flashcard_items)} فلش‌کارت، {len(summary_items)} خلاصه، '
            f'{len(tip_items)} نکته آزمونی و {len(question_items)} تست.'
        ))
