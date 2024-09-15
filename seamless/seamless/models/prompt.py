from django.db import models
from .base_model import BaseModel

class Prompt(BaseModel):
    style = models.CharField(max_length=500)
    object = models.TextField(max_length=500)
    prompt = models.TextField(max_length=500)
    is_active = models.BooleanField(default=True)
    is_test = models.BooleanField(default=False)
    order = models.IntegerField()
    