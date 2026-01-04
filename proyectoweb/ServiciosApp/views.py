""" """
from django.shortcuts import render

from ServiciosApp.models import Servicio

# Create your views here.

# servicio
def servicios(request)-> render:
    """Vista para la página de servicios."""
    lista_servicios = Servicio.objects.all()
    return render(request, 'servicios.html', {'servicios': lista_servicios})


