from django.contrib import admin
from seamless.models import Plan

@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'annual_price', 'monthly_price')
    list_filter = ('is_active',)
    fields = [
      'name', 'description', ('monthly_price', 'annual_price','annual_discount'),
      'is_active', 'features'
    ]