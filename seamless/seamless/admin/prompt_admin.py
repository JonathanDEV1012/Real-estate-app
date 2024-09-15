from django.contrib import admin
from seamless.models import Prompt

@admin.register(Prompt)
class PromptAdmin(admin.ModelAdmin):
    list_display = ('style', 'object', 'prompt')
    list_filter = ('is_active', 'is_test')
    fields = [
      'style', 'object', 'prompt', 'is_active',
      'is_test'
    ]