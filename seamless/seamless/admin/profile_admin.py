from django.contrib import admin
from seamless.models import Profile, ProfilePlan

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'lead', 'is_active')
    list_filter = ('is_active',)
    fields = [
      'user', 'lead'            #removed initial_credits from fields
    ]


@admin.register(ProfilePlan)
class ProfilePlanAdmin(admin.ModelAdmin):
    list_display = ('profile', 'plan', 'is_active', 'next_payment_at')
    list_filter = ('plan', 'is_active')
    fields = [
      'profile', 'plan', 'start_at', 'renewal_at', 'is_active',
      'cancel_at', 'cancelled_at', 'last_payment_at', 'next_payment_at'
    ]


