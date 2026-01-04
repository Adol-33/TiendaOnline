"""URLs para la aplicación de autenticación."""

from django.urls import path
from .views import RegistroForm, logout_view, login_view



urlpatterns = [
    path('', RegistroForm.as_view(), name='registro_usuario'),
    path('logout/', logout_view, name='logout_usuario'),
    path('login/', login_view, name='login_usuario'),
]
