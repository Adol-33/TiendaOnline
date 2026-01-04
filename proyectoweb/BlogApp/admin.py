""" Configuración del administrador para la aplicación del blog. """
from django.contrib import admin
from .models import Categorias, Post

# Register your models here.


class CategoriasAdmin(admin.ModelAdmin):
    """ Configuración del administrador para la aplicación BlogApp. """
    readonly_fields = ('created', 'updated')
    list_display = ('nombre', 'created', 'updated')
    search_fields = ('nombre',)


class PostAdmin(admin.ModelAdmin):
    """ Configuración del administrador para la aplicación BlogApp. """
    readonly_fields = ('created', 'updated')
    list_display = ('titulo', 'autor', 'created', 'updated')
    search_fields = ('titulo', 'autor__username')


admin.site.register(Categorias, CategoriasAdmin)
admin.site.register(Post, PostAdmin)

