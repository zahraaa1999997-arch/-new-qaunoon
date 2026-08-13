from rest_framework import viewsets
from .models import Quiz, Question, Flashcard, Summary, ExamTip
from .serializers import (
    QuizSerializer,
    QuestionSerializer,
    FlashcardSerializer,
    SummarySerializer,
    ExamTipSerializer,
)


class QuizViewSet(viewsets.ModelViewSet):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer


class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer


class FlashcardViewSet(viewsets.ModelViewSet):
    queryset = Flashcard.objects.select_related('article').all()
    serializer_class = FlashcardSerializer


class SummaryViewSet(viewsets.ModelViewSet):
    queryset = Summary.objects.select_related('article').all()
    serializer_class = SummarySerializer


class ExamTipViewSet(viewsets.ModelViewSet):
    queryset = ExamTip.objects.select_related('article').all()
    serializer_class = ExamTipSerializer
