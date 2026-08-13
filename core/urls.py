from django.contrib import admin
from django.urls import path, include
from .views import home_view

urlpatterns = [
    path('accounts/', include('accounts.urls')),
    path('', home_view, name='home'),
    path('admin/', admin.site.urls),
    path('api/laws/', include('laws.urls')),
    path('laws/', include('laws.urls')),
    path('api/quizzes/', include('quizzes.urls')),
    path('quizzes/', include('quizzes.urls')),
    path('api/subscriptions/', include('subscriptions.urls')),
    path('subscriptions/', include('subscriptions.urls')),
    path('plans/', include('subscriptions.urls')),
    path('api/ai/', include('ai_assistant.urls')),
    path('ai/', include('ai_assistant.urls')),
]
