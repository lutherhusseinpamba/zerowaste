from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Subscription
from .mpesa import stk_push
from django.http import HttpResponse
import json
from datetime import timedelta, datetime

SUBSCRIPTION_FEE = 1  # KES

def subscribe(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        user = request.user  # currently logged-in user

        # Call STK push with the logged-in user id
        response = stk_push(user.id, phone, SUBSCRIPTION_FEE)

        return render(request, "subscriptions/payment_sent.html", {"response": response})

    return render(request, "subscriptions/subscribe.html", {"fee": SUBSCRIPTION_FEE})

# Callback URL
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def mpesa_callback(request):
    data = json.loads(request.body)
    try:
        result_code = data['Body']['stkCallback']['ResultCode']
        transaction_id = data['Body']['stkCallback']['CheckoutRequestID']

        # Assuming you stored user_id when creating STK request
        user_id = data['Body']['stkCallback']['CustomData']['user_id']
        from accounts.models import User
        user_id = stk_callback['AccountReference']
        user = User.objects.get(id=int(user_id))


        subscription, created = Subscription.objects.get_or_create(user=user)

        if result_code == 0:
            subscription.is_active = True
            subscription.transaction_id = transaction_id
            subscription.started_at = timezone.now()
            subscription.expires_at = timezone.now() + timedelta(days=30)
            subscription.save()

    except Exception as e:
        print("Error in callback:", e)

    return HttpResponse("OK")


