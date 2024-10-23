from django.db import models
from .base_model import BaseModel

class Lead(BaseModel):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100)
    industry = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    country = models.CharField(max_length=150)
    company = models.CharField(max_length=200)
    invited = models.BooleanField(default=False, blank=True)
    invited_at = models.DateField(null=True, blank=True)
    onboarded = models.BooleanField(default=False, blank=True)
    onboarded_at = models.DateField(null=True, blank=True)
    offboarded = models.BooleanField(default=False)
    offboarded_reason = models.TextField(max_length=200)
    offboarded_at = models.DateField(null=True, blank=True)
    