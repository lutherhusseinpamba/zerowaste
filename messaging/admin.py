from django.contrib import admin
from .models import Message

class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'sender', 'receiver', 'timestamp', 'subject')  # use 'timestamp' instead of 'sent_at'
    list_filter = ('sender', 'receiver')
    search_fields = ('subject', 'content')

admin.site.register(Message, MessageAdmin)

