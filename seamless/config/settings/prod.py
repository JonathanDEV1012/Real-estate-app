from default import *

ENV = 'production'
FRONT_END_URL=''

#Stripe
STRIPE_PRIVATE_KEY = os.environ.get('STRIPE_PRIVATE_KEY', '')
STRIPE_PUBLISHABLE_KEY = os.environ.get('STRIPE_PRIVATE_KEY', '')
STRIPE_WEBHOOK_KEY = os.environ.get('STRIPE_WEBHOOK_KEY', '')

#MailChimp
MAILCHIMP_TRANSACTIONAL_API_KEY = os.environ.get('MAILCHIMP_TRANSACTIONAL_API_KEY', '')