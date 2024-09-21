from django.db import models
from .base_model import BaseModel

from .profile import Profile
from .image import Image

REQUEST_TYPE_CHOICES = (
    ('generate', 'Generate Images'),
    ('remix', 'Remix Images'),
    ('vary', 'Vary 1 Image'),
    ('upscale', 'Upscale 1 Image'),
)

class ProfileAPIRequest(BaseModel):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    prompt = models.CharField(max_length=500)
    type = models.TextField(choices=REQUEST_TYPE_CHOICES)
    credit_cost = models.DecimalField(decimal_places=2, max_digits=10)
    generation_feedback = models.CharField(max_length=500)
    # Link message to request
    message_id = models.CharField(max_length=500, null=True)



class APIRequestImages(BaseModel):
    image = models.ForeignKey(Image, on_delete=models.CASCADE)
    profile_api_request = models.ForeignKey(ProfileAPIRequest, on_delete=models.CASCADE)
    downloaded = models.BooleanField(default=False)
    # Positive is True when Thumbs up. False means thumbs down
    positive_rating = models.BooleanField(default=False)
