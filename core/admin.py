from django.contrib import admin
from .models import LaundryOrder

@admin.register(LaundryOrder)
class LaundryOrderAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'name', 'phone', 'area', 'status', 'pickup_date')
    search_fields = ('order_id', 'phone', 'name')
