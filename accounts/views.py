from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

from .forms import RegisterForm
from .models import User
from django.contrib import messages
from subscriptions.models import Subscription
from django.utils import timezone

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Create default subscription (inactive)
            Subscription.objects.create(
                user=user,
                plan_name='Free Trial',  # Or leave blank
                is_active=False,
                started_at=None,
                expires_at=None
            )

            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')  # redirect to login page

        else:
            # form invalid, show errors
            return render(request, 'accounts/register.html', {'form': form})

    else:
        form = RegisterForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            # Check subscription
            subscription = Subscription.objects.filter(user=user).first()
            now = timezone.now()
            if subscription and subscription.is_active and (subscription.expires_at is None or subscription.expires_at > now):
                if user.role == 'producer':
                    return redirect('waste:dashboard')
                elif user.role == 'buyer':
                    return redirect('buyers:explore')
            else:
                messages.info(request, "Your subscription is inactive or expired. Please subscribe.")
                return redirect('subscriptions:subscribe')

        else:
            messages.error(request, "Invalid username or password")
            return render(request, 'accounts/login.html')

    return render(request, 'accounts/login.html')
