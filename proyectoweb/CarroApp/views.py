""" Vistas para el manejo del carro de compras. """

from django.shortcuts import redirect

from TiendaApp.models import Producto
from .carro import Carro


# Create your views here.


def agregar_producto(request, producto_id):
    """ Vista para agregar un producto al carro de compras. """
    carro = Carro(request)
    producto = Producto.objects.get(id=producto_id)
    carro.agregar(producto)
    return redirect("tienda")

def eliminar_producto(request, producto_id):
    """ Vista para eliminar un producto del carro de compras. """
    carro = Carro(request)
    producto = Producto.objects.get(id=producto_id)
    carro.eliminar(producto)
    return redirect("tienda")

def restar_producto(request, producto_id):
    """ Vista para restar una unidad de un producto en el carro de compras. """
    carro = Carro(request)
    producto = Producto.objects.get(id=producto_id)
    carro.restar(producto)
    return redirect("tienda")

def limpiar_carro(request):
    """ Vista para limpiar el carro de compras. """
    carro = Carro(request)
    carro.limpiar()
    return redirect("tienda")



