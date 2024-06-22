

def reset_password(user_email, url):
  return {
        'from_email': 'support@seamless-studio.com',
        'subject': 'Reset your password',
        'text': 'Click on the link to reset your password',
        'to': [
            {
                'email': f'{user_email}',
                'type': 'to'
            },
        ]
    }