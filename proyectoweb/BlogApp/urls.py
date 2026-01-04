""" URLs para la aplicación del blog. """

from django.urls import path
from .views import blog, categorias

urlpatterns = [
    path('', blog, name='blog'),
    path('categoria/<int:categoria_id>/', categorias, name='categoria'),
]
