from django.db import models

from .base_model import BaseModel
from seamless.models import Profile


class Team(BaseModel):
    team_name = models.CharField()
    organisation_name = models.CharField()
    team_admin = models.ForeignKey(Profile, related_name="team_admin", on_delete=models.SET_NULL, null=True)
    uploaded_images = models.ManyToManyField('ProfileImages', related_name="uploaded_by_team")
    members  = models.ManyToManyField(Profile, through='TeamMembers')



class TeamProfiles(BaseModel):
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True)
    member = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True)
    is_active = models.BooleanField(default=True)
    added_at = models.DateTimeField(auto_add=True)
    removed_at = models.DateTimeField()
    
