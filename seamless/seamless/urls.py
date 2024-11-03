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
from django.urls import path, include

from seamless.views import *

urlpatterns = [
    #Stripe
    path('payment/create-checkout-session/', create_checkout_session, name="stripe-checkout"),
    path('payment/customer-portal/', customer_portal, name="stripe-customer-portal"),
    path('payment/webhook/', webhook_received ,name="stripe-webhook"),

    # Lead
    path('lead/', create_lead, name="create_lead"),
    path('lead/<int:id>/', get_lead, name="get_lead_by_id"),
    path('leads/', get_leads, name="get_all_leads"),
    path('leads/invite/', invite_leads , name="invite_leads"),

    #Profile
    path('profile/<int:id>/', get_profile, name="get_profile"),
    path('profiles/', get_profiles, name="get_all_profiles"),

    path('profile/<int:id>/images/', get_profile_images, name="get_profile_images"),
    path('profile/<int:id>/images/create/', create_profile_image, name="create_profile_images"),
    path('profile/<int:id>/image/<int:image_id>/', delete_profile_image, name="delete_profile_image"),
    
    # API Request Images
    path('api-image/<int:id>/rate/', rate_image, name="rate_api_image"),
    path('api-image/<int:id>/download/', download_image, name="download_api_image"),
    path('api-image/<int:id>/', get_my_api_images, name="my_api_images"),
    path('api-image/<int:id>/feedback/', save_generation_feedback, name="feedback_api_image"),
    path('api-image/generate/', generate_image, name = 'generate_api_image'),

    #Plan
    path('plan/<int:id>/', get_plan, name="get_plan"),
    path('plans/', get_plans, name="get_all_plans"),

    #ProfilePlan
    path('profile/<int:id>/plan/', get_active_plan_by_profile, name="get_active_plan_by_profile"),
    path('profile/<int:id>/plan/<int:plan_id>/signup/', signup_plan, name="signup_plan_by_profile"),
    path('profile/<int:id>/plan/cancel/', cancel_plan, name="cancel_plan_by_profile"),

    #Prompts
    path('prompts', get_prompts, name="get_prompts"),
]