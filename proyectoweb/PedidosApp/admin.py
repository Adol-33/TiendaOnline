""" Admin configuration for PedidosApp. """

from django.contrib import admin

from .models import Pedido, LineaPedido

# Register your models here.


class PedidosAdmin(admin.ModelAdmin):
    """Configuración del panel de administración para Pedidos."""

    list_display = ('id', 'user', 'created_at')
    ordering = ('created_at',)

    class Meta:
        """ Metadatos del modelo Pedido. """
        db_table = 'pedidos'
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
        ordering = ['id']


class LineaPedidoInline(admin.ModelAdmin):
    """ """
    list_display = ('pedido', 'producto', 'cantidad')
    search_fields = ('producto__nombre', 'pedido__id')
    list_filter = ('pedido',)
    ordering = ('pedido',)

    class Meta:
        """ Metadatos del modelo Línea de pedido. """

        db_table = 'lineas_pedido'
        verbose_name = 'Línea de pedido'
        verbose_name_plural = 'Líneas de pedido'
        ordering = ['id']


admin.site.register(Pedido, PedidosAdmin)
admin.site.register(LineaPedido, LineaPedidoInline)
