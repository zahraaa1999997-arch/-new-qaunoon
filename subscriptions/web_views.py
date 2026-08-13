from django.shortcuts import render
from .models import Plan


def plan_list_view(request):
    plans = Plan.objects.filter(is_active=True).order_by('price')
    return render(request, 'subscriptions/plan_list.html', {'plans': plans})


def payment_status_view(request):
    status = request.GET.get('status', 'success')
    transaction_id = request.GET.get('trx', '984102')
    return render(request, 'subscriptions/payment_status.html', {
        'status': status,
        'transaction_id': transaction_id
    })
