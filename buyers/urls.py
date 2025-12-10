from django.urls import path
from . import views

urlpatterns = [
    path('explore/', views.explore_waste, name='explore_waste'),
    path('waste/<int:id>/', views.waste_detail, name='waste_detail'),
]
