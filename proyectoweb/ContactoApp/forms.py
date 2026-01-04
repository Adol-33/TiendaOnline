""" Formulario de contacto con validación y estandarización de campos.  """
from django import forms

class ContactoForm(forms.Form):
    """Formulario de contacto con validaciones básicas y normalización mínima."""
    nombre = forms.CharField(
        label='Nombre',
        max_length=50,
        min_length=2,
        strip=True,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Tu nombre completo'})
    )
    asunto = forms.CharField(
        label='Asunto',
        max_length=150,
        min_length=2,
        strip=True,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Motivo de tu mensaje'})
    )
    email = forms.EmailField(
        label='Correo Electrónico',
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'tucorreo@ejemplo.com'})
    )
    mensaje = forms.CharField(
        label='Mensaje',
        min_length=2,
        strip=True,
        required=True,
        widget=forms.Textarea(attrs={'placeholder': 'Escribe tu mensaje aquí...', 'rows': 6})
    )

    def clean_nombre(self) -> str:
        """Normaliza nombre: colapsa espacios y aplica Title Case."""
        nombre = self.cleaned_data['nombre']
        nombre = " ".join(nombre.split())
        return nombre.title()

    def clean_email(self) -> str:
        """Normaliza email a minúsculas."""
        return self.cleaned_data['email'].strip().lower()