"""
URL configuration for seamless project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from rest_framework.permissions import AllowAny
from rest_framework.schemas import get_schema_view
from rest_framework import renderers


from allauth.account.views import (
  signup as account_signup,
  login, 
  logout, 
  password_change,
  password_reset, 
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

import yaml
from django.http import JsonResponse
from .views import mail

# def swagger_json(request):
#     with open('../swagger.yaml', 'r') as file:
#         print(file)
#         yaml_content = yaml.safe_load(file)
#     return JsonResponse(yaml_content)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('seamless.urls')),

    #Auth Urls
    path('accounts/signup/', account_signup, name="account_signup"),
    path('accounts/login/', login, name="account_login"),
    path('accounts/logout/', logout, name="account_logout"),
    path('accounts/password/reset/', password_reset, name="password_reset"),
    path('accounts/password/change/', password_change, name="password_change"),

    #Social Logins
    path('accounts/', include('allauth.socialaccount.urls')),

    # JWT Tokens - Default only sends user_id - may need to customise to send user
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    #Docs
    # path('docs/', swagger_json, name='swagger-json'),

    #Email testing
    path('transactional/', mail.send_view, name='mailchimp-send')
]
