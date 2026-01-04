""" Views de la aplicación TiendaApp."""
from django.shortcuts import render
from django.views.decorators.cache import never_cache
from .models import Producto

# Create your views here.


# Tienda
@never_cache
def tienda(request)-> render:
    """Vista para la página de tienda."""
    productos = Producto.objects.all()
    return render(request, 'tienda.html', {'productos': productos})







