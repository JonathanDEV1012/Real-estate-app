from django.contrib import admin
from seamless.models import Image

@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ('name', 'rated_good', 'feedback_description')
    list_filter = ('is_public', 'rated_good')
    fields = [
      'name', 'image', 'is_public', 'rated_good',
      'feedback_description'
    ]