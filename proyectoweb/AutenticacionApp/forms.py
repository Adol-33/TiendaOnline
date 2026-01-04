""" Formularios de la aplicación de autenticación. """
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegistroForm(UserCreationForm):
    """Formulario para el login de usuario."""

    username = forms.CharField(label='Nombre de usuario',
                               max_length=30,
                               widget=forms.TextInput(
                                   attrs={'class': 'form-control',
                                          'placeholder': 'Ingrese su nombre de usuario'}))

    password1 = forms.CharField(label='Contraseña',
                                max_length=12,
                                min_length=8,
                                help_text='Ingrese una contraseña entre 8 y 12 caracteres.',
                                required=True,
                                widget=forms.PasswordInput(
                                    attrs={'class': 'form-control',
                                           'placeholder': 'Ingrese su contraseña'}))

    password2 = forms.CharField(label='Confirmar Contraseña',
                                max_length=12,
                                min_length=8,
                                help_text='Ingrese la misma contraseña para verificación.',
                                required=True,
                                widget=forms.PasswordInput(
                                    attrs={'class': 'form-control',
                                           'placeholder': 'Confirme su contraseña'}))

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')