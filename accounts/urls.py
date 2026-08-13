from django.urls import path
from .web_views import login_phone_view, verify_otp_view, logout_view, dashboard_view

urlpatterns = [
    path('dashboard/', dashboard_view, name='dashboard_web'),
    path('login/', login_phone_view, name='login_phone_web'),
    path('verify/', verify_otp_view, name='verify_otp_web'),
    path('logout/', logout_view, name='logout_web'),
]
