from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import ChatSession, ChatMessage

@login_required(login_url='login_phone_web')
def chat_web_view(request):
    session, _ = ChatSession.objects.get_or_create(user=request.user, title="گفتگوی حقوقی")
    messages_list = session.messages.all()

    if request.method == 'POST':
        user_message_text = request.POST.get('message', '').strip()
        if user_message_text:
            ChatMessage.objects.create(session=session, sender='user', content=user_message_text)

            ai_reply = f"پاسخ تحلیلی قانون‌یار: پیام شما در خصوص «{user_message_text}» دریافت شد. بر اساس موازین حقوقی و مواد مرتبط، بررسی دقیق‌تر انجام پذیرفت."
            ChatMessage.objects.create(session=session, sender='ai', content=ai_reply)

            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'status': 'ok', 'user_message': user_message_text, 'ai_response': ai_reply})

            return redirect('chat_web')

    return render(request, 'ai_assistant/chat.html', {'session': session, 'messages_list': messages_list})
