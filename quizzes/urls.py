from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    QuizViewSet,
    QuestionViewSet,
    FlashcardViewSet,
    SummaryViewSet,
    ExamTipViewSet,
)
from .web_views import (
    quiz_list_view,
    take_quiz_view,
    random_quiz_view,
    flashcards_view,
    summaries_view,
    exam_tips_view,
)

router = DefaultRouter()
router.register(r'quizzes', QuizViewSet)
router.register(r'questions', QuestionViewSet)
router.register(r'flashcards', FlashcardViewSet)
router.register(r'summaries', SummaryViewSet)
router.register(r'exam-tips', ExamTipViewSet)

urlpatterns = [
    path('web/', quiz_list_view, name='quiz_list_web'),
    path('web/random/', random_quiz_view, name='random_quiz_web'),
    path('web/summaries/', summaries_view, name='summaries_web'),
    path('web/exam-tips/', exam_tips_view, name='exam_tips_web'),
    path('flashcards/', flashcards_view, name='flashcards_web'),
    path('web/<int:pk>/', take_quiz_view, name='take_quiz_web'),
    path('', include(router.urls)),
]
