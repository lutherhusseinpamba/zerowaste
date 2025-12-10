from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create/', views.create_listing, name='create_listing'),
    path('edit/<int:listing_id>/', views.edit_listing, name='edit_listing'),
    path('delete/<int:listing_id>/', views.delete_listing, name='delete_listing'),
    path('explorer/', views.waste_explorer, name='waste_explorer'),
    path('my-listings/', views.my_listings, name='my_listings'),
]
