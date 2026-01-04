""" URLs para la aplicación ProyectoWebApp."""

# Importar urls de django.
from django.urls import path

# Busqueda de configuración para archivos multimedia
from django.conf import settings # Importar configuración de settings.

# Configuración para servir archivos multimedia durante el desarrollo.
# Importar función para servir archivos estáticos y multimedia.
from django.conf.urls.static import static

# Vistas importadas de ProyectoWebApp/views.py
from .views import home

app_name = 'ProyectoWebApp'


urlpatterns = [
    path('', home, name= 'home'),
]

# Configuración para servir archivos multimedia durante el desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


