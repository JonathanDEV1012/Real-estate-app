from django.db import models
from .base_model import BaseModel


class Image(BaseModel):
    name = models.CharField(max_length=100)
    url = models.URLField(max_length=500)
    size = models.PositiveIntegerField()
    width = models.PositiveIntegerField()
    height = models.PositiveIntegerField()
    is_public = models.BooleanField(default=False)
    rated_good = models.BooleanField(null=True, blank=True)
    feedback_description = models.CharField(null=True, blank=True, max_length=500)
