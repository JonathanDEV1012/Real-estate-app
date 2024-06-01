from django.contrib import admin
from seamless.models import Lead

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('email', 'name', 'company', 'invited', 'onboarded', 'offboarded')
    list_filter = ('invited', 'onboarded', 'offboarded')
    fields = [
        'email', 'name', ('title', 'company'), 'industry', 'country',
        ('invited', 'invited_at'), ('onboarded', 'onboarded_at'), 
        ('offboarded', 'offboarded_at' , 'offboarded_reason'),
    ]