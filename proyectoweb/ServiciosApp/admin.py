""" Configuración del administrador para la aplicación de servicios. """

from django.contrib import admin

from .models import Servicio

# Register your models here.


class ServicioAdmin(admin.ModelAdmin):
    """Configuración del administrador para el modelo Servicio."""

    list_display = ('titulo', 'created', 'updated')
    search_fields = ('titulo', 'contenido')
    list_filter = ('created', 'updated')
    readonly_fields = ('created', 'updated') # <-- Campos de solo lectura Importante



admin.site.register(Servicio, ServicioAdmin)

