from django.contrib import admin
from .models import BuyerProfile

@admin.register(BuyerProfile)
class BuyerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'company_name', 'location', 'phone')
