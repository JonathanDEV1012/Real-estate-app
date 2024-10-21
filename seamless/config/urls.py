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
from rest_framework.schemas import get_schema_view
from rest_framework import renderers



# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
# )

import yaml
from django.http import JsonResponse
from .views import SignInView, send_view, SignUpView, PasswordResetView, PasswordResetConfirmView, LogoutView

# def swagger_json(request):
#     with open('../swagger.yaml', 'r') as file:
#         print(file)
#         yaml_content = yaml.safe_load(file)
#     return JsonResponse(yaml_content)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('seamless.urls')),

    #Auth Urls
    path('auth/signup/', SignUpView.as_view(), name="signup"),
    path('auth/login/', SignInView.as_view(), name="login"),
    path('auth/logout/', LogoutView.as_view(), name="logout"),
    path('auth/password-reset/', PasswordResetView.as_view(), name="password_reset"),
    path('auth/confirm-password-reset/<uidb64>/<token>', PasswordResetConfirmView.as_view(), name="password_change"),

    #Social Logins
    # path('accounts/', include('allauth.socialaccount.urls')),

    #Docs
    # path('docs/', swagger_json, name='swagger-json'),

    #Email testing
    path('transactional/', send_view, name='mailchimp-send')
]
