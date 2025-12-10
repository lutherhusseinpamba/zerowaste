from django.contrib import admin
from .models import WasteListing

@admin.register(WasteListing)
class WasteListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'quantity', 'producer', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'description', 'producer__username')

