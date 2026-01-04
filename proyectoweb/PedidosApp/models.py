""" Modelos de la aplicación de pedidos. """

from django.db import models
from django.db.models import F, Sum, FloatField
from django.contrib.auth import get_user_model
from TiendaApp.models import Producto

User = get_user_model() # Obtener el modelo de usuario activo.

# Create your models here.


class Pedido(models.Model):
    """ Modelo para los pedidos realizados por los usuarios. """

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = models.Manager()

    def __str__(self) -> str:
        """ Representación en cadena del pedido. """
        return str(self.id)

    @property
    def total_items(self) -> int:
        """ Calcula el total de ítems en el pedido. """
        return self.lineas_pedido.aggregate(total=Sum(F('cantidad') * F('cantidad'), output_field=FloatField()))['total'] or 0

    class Meta:
        """ Metadatos del modelo Pedido. """
        db_table = 'pedidos'
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
        ordering = ['id']



class LineaPedido(models.Model):
    """ Modelo para las líneas de pedido. """

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='lineas_pedido')
    cantidad = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = models.Manager()

    def __str__(self) -> str:
        """ Representación en cadena de la línea de pedido. """

        return f"{self.cantidad} x {self.producto.nombre}"

    class Meta:
        """ Metadatos del modelo Línea de pedido. """

        db_table = 'lineas_pedido'
        verbose_name = 'Línea de pedido'
        verbose_name_plural = 'Líneas de pedido'
        ordering = ['id']