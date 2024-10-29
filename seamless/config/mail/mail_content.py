
def get_email_content(template, user_email):
    if template == 'password_reset':
        return {
                'from_email': 'hello@seamless-studio.com',
                'from_name': 'Seamless Support',
                'subject': 'Reset your password',
                'to': [
                    {
                        'email': f'{user_email}',
                        'type': 'to'
                    },
                ]
            }
    else:
        return {
            'from_email': 'hello@seamless-studio.com',
            'from_name': 'Seamless Support',
            'subject': 'Account details successfully updated',
            'to': [
                {
                    'email': f'{user_email}',
                    'type': 'to'
                },
            ]
        }



def get_email_template_content(template, user, url):
    # Build password reset url with django library
    if template == 'password_reset':
        return [
            {
                'full_name': user.username
            },{
                'url': ''
            }]
    else:
        return [{'full_name': user.username}]