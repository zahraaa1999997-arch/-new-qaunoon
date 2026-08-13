from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import OTPCode

User = get_user_model()

@login_required(login_url='login_phone_web')
def dashboard_view(request):
    return render(request, 'accounts/dashboard.html')

def login_phone_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_web')

    if request.method == 'POST':
        phone_number = request.POST.get('phone_number', '').strip()
        if len(phone_number) == 11 and phone_number.startswith('09'):
            otp = OTPCode.generate_code(phone_number)
            request.session['auth_phone'] = phone_number
            messages.info(request, f"کد تایید موقت شما برای تست: {otp.code}")
            return redirect('verify_otp_web')
        else:
            messages.error(request, "لطفاً یک شماره موبایل معتبر ۱۱ رقمی وارد کنید.")

    return render(request, 'accounts/login_phone.html')

def verify_otp_view(request):
    phone_number = request.session.get('auth_phone')
    if not phone_number:
        return redirect('login_phone_web')

    if request.method == 'POST':
        code = request.POST.get('code', '').strip()
        otp = OTPCode.objects.filter(phone_number=phone_number).last()

        if otp and otp.code == code and otp.is_valid():
            user, _ = User.objects.get_or_create(username=phone_number)
            login(request, user)
            otp.delete()
            del request.session['auth_phone']
            messages.success(request, "با موفقیت وارد حساب کاربری خود شدید.")
            return redirect('dashboard_web')
        else:
            messages.error(request, "کد وارد شده اشتباه است یا انقضای آن تمام شده.")

    return render(request, 'accounts/verify_otp.html', {'phone_number': phone_number})

def logout_view(request):
    logout(request)
    messages.info(request, "از حساب کاربری خود خارج شدید.")
    return redirect('home')
