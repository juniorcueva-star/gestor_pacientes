from django.urls import path
from . import views

urlpatterns = [
    path('pacientes/', views.lista_pacientes, name='lista_pacientes'),
    path('doctores/', views.lista_doctores, name='lista_doctores'),
]