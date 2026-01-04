""" Views para la aplicación ProyectoWebApp."""

from django.shortcuts import render

from CarroApp.carro import Carro



# Create your views here.

# Incio
def home(request)-> render:
    """Vista para la página de inicio."""
    carro = Carro(request)
    return render(request, 'ProyectoWebApp/home.html', {})



