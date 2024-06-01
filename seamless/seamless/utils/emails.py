from email_validator import (
  validate_email, EmailNotValidError,
  EmailSyntaxError, EmailSyntaxError
)


email_dict = {
    'onboarding': 'template',
    'welcome': '',
    'offboarding': '',
    'plan_signup': '',
    'payment_renewal': '',
}

# Note: emails with test will fail
def send_email_to_lead(lead, email_type):
    email = lead.email
    try:
        email_info = validate_email(email, check_deliverability=True)
        normalized_email = email_info.normalized
        template = email_dict[email_type]
        if template and normalized_email:
            print('we are sending the email')
            return True
    except EmailSyntaxError:
        print('email' + email + 'is not syntacitically correct email')
        return False
    except EmailSyntaxError:
        print('email' + email + 'cannot be delivered')
        return False
    except EmailNotValidError as e:
        print('email' + email + 'is not valid email' + '. It has the error ', str(e) )
        return False