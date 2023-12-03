from django.db import models
from .base_model import BaseModel

#Confer with Stripe - if we need/store this down etc
class PaymentMethod(BaseModel):
    name = models.CharField()
    # details = models.JSONField()