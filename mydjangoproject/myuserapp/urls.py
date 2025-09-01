from . import views
from django.urls import path

urlpatterns = [
    path('', views.homepage),
    path('calculator', views.calculator),
    path('navbar/', views.navbar),
    path('about/', views.aboutpage),
    path('contact/', views.contactpage),
    path('services/', views.servicespage),
    path('login/', views.loginpage),
    path('signup/', views.signuppage),
]