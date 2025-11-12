from django.shortcuts import render,redirect
from django.views.generic import TemplateView, View, CreateView, DetailView,FormView
from django.http import JsonResponse
import json
from datetime import datetime
# from .forms import *
from .models import *
# Create your views here.

class UserRequiredMixin(object):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            pass
        else:
            return redirect('/login/')
        return super().dispatch(request, *args, **kwargs)


class Home(View):
    def get(self, request):
        current_month = datetime.now().month
        current_year = datetime.now().year
        trans = Tracker.objects.filter(date__month=current_month).order_by('-id')
        context = {'trans':trans}
        return render(request, 'index.html', context)
    

def transaction(request):
    trans = Tracker.objects.all()
    tlist = list(trans)
    return JsonResponse({"status":"success", "data":tlist})


def save_transation(request):
    amount = request.GET.get('amt')
    description = request.GET.get('descri')
    cat = Category.objects.get(id=1)
    Tracker.objects.create(usr=request.user, category=cat, amount=int(amount), remark=description)
    led = Ledger.objects.get(id=1)
    led.amount += int(amount)
    led.save()
    balance = led.amount
    return JsonResponse({'status':'success', 'amount':balance})

def save_expense(request):
    amount = request.GET.get('amt')
    description = request.GET.get('descri')
    cat = Category.objects.get(id=2)
    ledger = request.GET.get('ledger')
    Tracker.objects.create(usr=request.user, category=cat, amount=int(amount), remark=description)
    led = Ledger.objects.get(id=ledger)
    led.amount -= int(amount)
    led.save()
    balance = led.amount
    return JsonResponse({'status':'success', 'amount':balance})


def get_balance(request):
    led = Ledger.objects.get(id=1)
    ledger_list = Ledger.objects.all()
    current_month = datetime.now().month
    trans = Tracker.objects.filter(date__month=current_month).order_by('-id')
    transactions = []
    led_list = []
    for l in ledger_list:
        led_list.append({
            'id': l.id,
            'name': l.ledger_name,
            'amount': l.amount,
        })
    for t in trans:
        transactions.append({
            'id': t.id,
            'date': t.date,
            'amount': t.amount,
            'remark': t.remark,
            'user':t.usr.username
        })

    balance = led.amount
    return JsonResponse({'status':'success', 'amount':balance, 'transactions': transactions,'ledgerlist':led_list})


def transfer_amount(request):
    from_ledger_id = request.GET.get('ledger1')
    to_ledger_id = request.GET.get('ledger2')
    amount = int(request.GET.get('transferAmt'))
    description = request.GET.get('transferDesc')

    from_ledger = Ledger.objects.get(id=from_ledger_id)
    to_ledger = Ledger.objects.get(id=to_ledger_id)

    print(from_ledger, to_ledger, amount, description)

    if from_ledger.amount >= amount:
        from_ledger.amount -= amount
        to_ledger.amount += amount
        from_ledger.save()
        to_ledger.save()
        # LedgerTransfer record
        LedgerTransfer.objects.create(
            from_ledger=from_ledger,
            to_ledger=to_ledger,
            amount=amount,
            description=description,
            user=request.user
        )
        
        return JsonResponse({'status':'success', 'message':'Transfer completed successfully.'})
    else:
        return JsonResponse({'status':'error', 'message':'Insufficient funds in the source ledger.'})

