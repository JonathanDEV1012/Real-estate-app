from django.db import models
from .base_model import BaseModel

from .profile import ProfileImages
from .profile_api_request import ProfileAPIRequest

# 4 images returned will have 4 rows and 4 ratings if rated good/downloaded
class ProfileEditor(BaseModel):
    profile_api_request = models.ForeignKey(ProfileAPIRequest, null=True, on_delete=models.SET_NULL)
    profile_image = models.ForeignKey(ProfileImages, null=True, on_delete=models.SET_NULL)
    downloaded = models.BooleanField()
    # Positive is True when Thumbs up. False means thumbs down
    positive_rating = models.BooleanField()



class ProfileEditorActivty(BaseModel):
    profile_editor = models.ForeignKey(ProfileEditor, null=True, on_delete=models.SET_NULL)
    session = models.DateTimeField()
    duration = models.PositiveIntegerField()
    browser = models.CharField()
    device = models.CharField()



