from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='signup'),  # <- name here must match
    path('login/', views.login_view, name='login'),
]