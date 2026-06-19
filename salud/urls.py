from django.urls import path
from . import views

urlpatterns = [
    path('', views.paciente_list, name='paciente_list'),
    path('registrar/', views.paciente_create, name='paciente_create'),
]
