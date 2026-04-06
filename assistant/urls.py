from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('crop/', views.crop, name='crop'),

    path('disease/', views.disease, name='disease'),

    path('weather/', views.weather, name='weather'),

    path('chatbot/', views.chatbot, name='chatbot'),

]