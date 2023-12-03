from django.db import models
from .base_model import BaseModel
from django.contrib.postgres.fields import ArrayField

# To do make into own model once we sync with Product etc.
# Might need to name, description, amount, is_active etc
PLAN_FEATURE_CHOICES = (
    ('credit_top_ups', 'Optional credit top ups'),
    ('fast_gen_30h', '30h fast generations'),
    ('commercial_terms', 'General commercial terms'),
    ('limited_gen', 'Limited generations (~100/m)'),
    ('unlimied_gen', 'Unlimited relaxed generations')
)

# To do: Promotions table - Many to Many with Plan
class Plan(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=500, null=True, blank=True)
    monthly_price = models.DecimalField(decimal_places=2, max_digits=10)
    # Set annnual discount to be 20% or set annual price
    annual_discount_rate = models.DecimalField(null=True, blank=True, decimal_places=2, max_digits=10)
    annual_price = models.DecimalField(null=True, blank=True, decimal_places=2, max_digits=10)
    is_active = models.BooleanField(default=True)
    features = ArrayField(
        models.CharField(max_length=32, blank=True, choices=PLAN_FEATURE_CHOICES),
        default=list,
        blank=True,
    )