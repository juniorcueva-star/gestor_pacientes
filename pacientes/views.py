from django.shortcuts import render
from .models import Paciente, Doctor

def lista_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'pacientes/lista_pacientes.html', {'pacientes': pacientes})


def lista_doctores(request):
    doctores = Doctor.objects.all()
    return render(request, 'pacientes/lista_doctores.html', {'doctores': doctores})

def inicio(request):
    return render(request, 'pacientes/inicio.html')