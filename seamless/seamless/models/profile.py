from django.db import models

from .base_model import BaseModel
from seamless.models import User, Image, Plan, PaymentMethod
from .lead import Lead


class Profile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    lead = models.OneToOneField(Lead, on_delete=models.SET_NULL, null=True)
    uploaded_images = models.ManyToManyField('ProfileImages', related_name="uploaded_images")
    # TO DO: On plan cancel = delete payment method - keep payment history incase they need invoices
    # Check re Stripe
    payment_method = models.ForeignKey(PaymentMethod, on_delete=models.SET_NULL, null=True)
    initial_credits = models.IntegerField(default=10)
    # On Account cancel -> set offboarded details in leads for conversion tracking
    is_active = models.BooleanField(default=True)


# Login models to track usage
class ProfileLogins(BaseModel):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    login_date = models.DateTimeField()
    #Make enum?
    browser = models.CharField()
    device = models.CharField()


# Uploaded images by the user
class ProfileImages(BaseModel):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    image = models.ForeignKey(Image, on_delete=models.CASCADE)
    active = models.BooleanField()


class ProfilePlan(BaseModel):
    # Billing terms included in plan or another field on its own
    plan = models.ForeignKey(Plan, null=True, on_delete=models.SET_NULL)
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    start_at = models.DateField()
    renewal_at = models.DateField()
    is_active = models.BooleanField()
    cancel_at = models.DateField()
    cancelled_at = models.DateField()
    last_payment_at = models.DateField()
    next_payment_at = models.DateField()
