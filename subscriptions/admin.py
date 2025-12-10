from django.contrib import admin
from .models import Subscription

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('user', 'plan_name', 'is_active', 'started_at', 'expires_at')
    list_filter = ('plan_name', 'is_active')
    search_fields = ('user__username', 'plan_name')
