from django.shortcuts import redirect
from django.contrib import messages
from subscriptions.models import Subscription


class SubscriptionRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            path = request.path
            if not path.startswith('/subscriptions') and not path.startswith('/admin'):
                subscription = Subscription.objects.filter(user=request.user).first()
                if not subscription or not subscription.is_active:
                    messages.warning(request, "You must subscribe to access the platform.")
                    return redirect('subscriptions:subscribe')

        response = self.get_response(request)
        return response

