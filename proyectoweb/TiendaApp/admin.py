""" Admin del módulo TiendaApp. """
from django.contrib import admin

from .models import CategoriaProducto, Producto


# Register your models here.


class CategoriaProductoAdmin(admin.ModelAdmin):
    """ Configuración del administrador para el modelo CategoriaProducto. """
    list_display = ('nombre', 'descripcion', 'created', 'updated')
    search_fields = ('nombre',)
    ordering = ('created',)

class ProductoAdmin(admin.ModelAdmin):
    """ Configuración del administrador para el modelo Producto. """
    list_display = ('nombre', 'categoria', 'precio', 'disponible', 'created', 'updated')
    list_filter = ('categoria', 'disponible')
    search_fields = ('nombre', 'descripcion')
    ordering = ('created',)

admin.site.register(CategoriaProducto, CategoriaProductoAdmin)
admin.site.register(Producto, ProductoAdmin)