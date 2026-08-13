import random

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from laws.models import LawArticle
from .models import Quiz, Question, Flashcard, Summary, ExamTip


def quiz_list_view(request):
    quizzes = Quiz.objects.all().order_by('-created_at')
    return render(request, 'quizzes/quiz_list.html', {'quizzes': quizzes})


def _calculate_score(questions, request, negative_marking=True, negative_ratio=3):
    correct_count = 0
    wrong_count = 0
    unanswered_count = 0

    for question in questions:
        selected_option = request.POST.get(f'question_{question.id}')
        if not selected_option:
            unanswered_count += 1
            continue
        try:
            selected_option = int(selected_option)
        except (TypeError, ValueError):
            unanswered_count += 1
            continue

        if selected_option == question.correct_option:
            correct_count += 1
        else:
            wrong_count += 1

    total_questions = len(questions)
    negative = (wrong_count / negative_ratio) if negative_marking and negative_ratio else 0
    raw_score = correct_count - negative
    score_percentage = (raw_score / total_questions) * 100 if total_questions else 0
    grade_out_of_20 = score_percentage / 5

    return {
        'correct_count': correct_count,
        'wrong_count': wrong_count,
        'unanswered_count': unanswered_count,
        'total_questions': total_questions,
        'raw_score': raw_score,
        'score_percentage': score_percentage,
        'grade_out_of_20': grade_out_of_20,
        'negative_marking': negative_marking,
        'negative_ratio': negative_ratio,
        'questions': questions,
    }


def _questions_for_quiz(quiz):
    queryset = Question.objects.filter(quiz=quiz).select_related('article')
    if quiz.random_questions:
        count = min(quiz.question_count or queryset.count(), queryset.count())
        return list(queryset.order_by('?')[:count])
    return list(queryset.order_by('id')[:quiz.question_count] if quiz.question_count else queryset.order_by('id'))


@login_required(login_url='login_phone_web')
def take_quiz_view(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    session_key = f'quiz_questions_{quiz.pk}'

    if request.method == 'POST':
        ids = request.session.get(session_key, [])
        questions = list(Question.objects.filter(id__in=ids).select_related('article')) if ids else _questions_for_quiz(quiz)
        questions_by_id = {question.id: question for question in questions}
        ordered_questions = [questions_by_id[qid] for qid in ids if qid in questions_by_id] if ids else questions
        result = _calculate_score(
            ordered_questions,
            request,
            negative_marking=quiz.negative_marking,
            negative_ratio=quiz.negative_ratio,
        )
        request.session.pop(session_key, None)
        return render(request, 'quizzes/quiz_result.html', {'quiz': quiz, **result})

    questions = _questions_for_quiz(quiz)
    request.session[session_key] = [question.id for question in questions]
    return render(request, 'quizzes/take_quiz.html', {
        'quiz': quiz,
        'questions': questions,
        'duration_minutes': quiz.duration_minutes,
        'negative_ratio': quiz.negative_ratio,
    })


@login_required(login_url='login_phone_web')
def random_quiz_view(request):
    quiz = Quiz.objects.filter(title='آزمون آزمایشی وکالت - نمونه').first()
    if quiz is None:
        quiz = Quiz.objects.create(
            title='آزمون آزمایشی وکالت - نمونه',
            description='نمونه آزمون چهارگزینه‌ای تصادفی با نمره منفی به سبک آزمون‌های آزمایشی وکالت',
            duration_minutes=30,
            negative_marking=True,
            negative_ratio=3,
            random_questions=True,
            question_count=30,
        )

    session_key = 'random_quiz_questions'

    if request.method == 'POST':
        ids = request.session.get(session_key, [])
        questions = list(Question.objects.filter(id__in=ids).select_related('article'))
        questions_by_id = {question.id: question for question in questions}
        ordered_questions = [questions_by_id[qid] for qid in ids if qid in questions_by_id]
        result = _calculate_score(
            ordered_questions,
            request,
            negative_marking=True,
            negative_ratio=3,
        )
        request.session.pop(session_key, None)
        return render(request, 'quizzes/quiz_result.html', {'quiz': quiz, **result})

    questions = list(Question.objects.filter(quiz=quiz).select_related('article'))
    if not questions:
        questions = list(Question.objects.filter(quiz__isnull=False).select_related('article'))
    count = min(30, len(questions))
    questions = random.sample(questions, count) if count else []
    request.session[session_key] = [question.id for question in questions]

    return render(request, 'quizzes/take_quiz.html', {
        'quiz': quiz,
        'questions': questions,
        'duration_minutes': 30,
        'negative_ratio': 3,
        'is_random_exam': True,
    })


@login_required(login_url='login_phone_web')
def flashcards_view(request):
    flashcards = list(
        Flashcard.objects.select_related('article', 'article__category').order_by('?')[:30]
    )
    return render(request, 'quizzes/flashcards.html', {'flashcards': flashcards})


@login_required(login_url='login_phone_web')
def summaries_view(request):
    summaries = Summary.objects.select_related('article', 'article__category').order_by('id')[:30]
    return render(request, 'quizzes/summaries.html', {'summaries': summaries})


@login_required(login_url='login_phone_web')
def exam_tips_view(request):
    exam_tips = ExamTip.objects.select_related('article', 'article__category').order_by('-priority', 'id')[:30]
    return render(request, 'quizzes/exam_tips.html', {'exam_tips': exam_tips})
