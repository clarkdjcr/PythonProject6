from django.urls import path
from . import views

urlpatterns = [
    path('', views.participant_registration, name='participant_registration'),
    path('success/', views.success, name='success'),
    path('participants/', views.participant_list, name='participant_list'),
]