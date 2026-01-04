""" URL de la aplicación PedidosApp. """

from django.urls import path
from .views import procesar_pedidos

urlpatterns = [
    path('', procesar_pedidos, name='procesar_pedidos')
]

