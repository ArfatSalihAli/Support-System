from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'created_by', 'assigned_to', 'created_at']
    list_filter = ['status']
    search_fields = ['title', 'description']
