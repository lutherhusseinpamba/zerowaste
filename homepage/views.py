from django.shortcuts import render

# Create your views here.
# homepage/views.py
def landing(request):
    return render(request, 'homepage/landing.html')

