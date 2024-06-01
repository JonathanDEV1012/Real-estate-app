from seamless.models import Lead
from seamless.utils.emails import send_email_to_lead


def invite_lead_to_onboard(leads):
  for lead in leads:
      if not lead.invited:
        sent = send_email_to_lead(lead, 'onboarding')
        if sent:
          lead.invited = True
          lead.save()
      
