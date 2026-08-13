from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('laws', '0001_initial'),
        ('quizzes', '0002_quiz_alter_flashcard_options_alter_question_options_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='quiz',
            name='duration_minutes',
            field=models.PositiveIntegerField(default=15, verbose_name='مدت آزمون (دقیقه)'),
        ),
        migrations.AddField(
            model_name='quiz',
            name='negative_marking',
            field=models.BooleanField(default=True, verbose_name='نمره منفی'),
        ),
        migrations.AddField(
            model_name='quiz',
            name='negative_ratio',
            field=models.PositiveSmallIntegerField(default=3, verbose_name='نسبت نمره منفی'),
        ),
        migrations.AddField(
            model_name='quiz',
            name='random_questions',
            field=models.BooleanField(default=False, verbose_name='انتخاب تصادفی سوالات'),
        ),
        migrations.AddField(
            model_name='quiz',
            name='question_count',
            field=models.PositiveIntegerField(default=30, verbose_name='تعداد سوالات آزمون'),
        ),
        migrations.CreateModel(
            name='ExamTip',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255, verbose_name='عنوان نکته آزمونی')),
                ('text', models.TextField(verbose_name='متن نکته')),
                ('priority', models.CharField(default='medium', max_length=20, verbose_name='اولویت')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('article', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='exam_tips', to='laws.lawarticle')),
            ],
        ),
        migrations.CreateModel(
            name='Summary',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255, verbose_name='عنوان خلاصه')),
                ('summary_text', models.TextField(verbose_name='متن خلاصه')),
                ('key_points', models.JSONField(blank=True, default=list, verbose_name='نکات کلیدی')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('article', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='summaries', to='laws.lawarticle')),
            ],
        ),
    ]
