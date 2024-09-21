from django.db import models
from .base_model import BaseModel


class Image(BaseModel):
    name = models.CharField(max_length=100, null=True)
    url = models.URLField(max_length=500, null=True)
    size = models.PositiveIntegerField(default=100)
    width = models.PositiveIntegerField(default=100)
    height = models.PositiveIntegerField(default=100)
    is_public = models.BooleanField(default=False)
    rated_good = models.BooleanField(null=True, blank=True)
    feedback_description = models.CharField(null=True, blank=True, max_length=500)
