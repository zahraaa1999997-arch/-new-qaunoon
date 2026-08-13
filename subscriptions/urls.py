from django.urls import path
from .web_views import payment_status_view, plan_list_view

urlpatterns = [
    path('', plan_list_view, name='plan_list_web'),
    path('web/', plan_list_view, name='plan_list_web'),
    path('status/', payment_status_view, name='payment_status_web'),
]
