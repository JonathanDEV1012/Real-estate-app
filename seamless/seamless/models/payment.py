from django.db import models
from .base_model import BaseModel

from .profile import ProfilePlan


# To do: Promotions table - Many to Many with Plan
# To do: Payment Dispute table - link to this table
class Payment(BaseModel):
    profile_plan = models.ForeignKey(ProfilePlan, on_delete=models.CASCADE)
    amount = models.DecimalField(decimal_places=2, max_digits=10)
    payment_date  = models.DateTimeField()
    is_successful = models.BooleanField()
    fail_reason = models.CharField(max_length=500)
    is_refunded = models.BooleanField()
    refunded_at = models.DateTimeField()
    refund_amount = models.DecimalField(decimal_places=2, max_digits=10)