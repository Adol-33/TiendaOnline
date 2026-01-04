""" Views de la aplicación de contacto. """
from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

from .forms import ContactoForm
# Create your views here.

# contacto
def contacto(request)-> render:
    """Vista para la página de contacto."""
    formulario_contacto = ContactoForm()
    if request.method == 'POST':
        # Cargar datos del formulario con los datos enviados por el usuario.
        formulario_contacto = ContactoForm(data=request.POST)
        # Validar el formulario.
        if formulario_contacto.is_valid():
            # Aquí se podrían procesar los datos del formulario
            nombre = formulario_contacto.cleaned_data['nombre']
            asunto = formulario_contacto.cleaned_data['asunto']
            email = formulario_contacto.cleaned_data['email']
            mensaje = formulario_contacto.cleaned_data['mensaje']

            # Enviar correo electrónico (configuración básica)
            mensaje_completo = f"Mensaje de {nombre} <{email}>:\n\n{mensaje}"
            send_mail(subject= asunto,
                      message= mensaje_completo,
                      from_email= settings.EMAIL_HOST_USER,
                      recipient_list= ['lacresta_20@hotmail.com'],
                      fail_silently= False)

            mensaje_exito = f"Gracias {nombre}, su mensaje ha sido enviado con éxito."
            return render(request, 'contacto.html', {'formulario_contacto': ContactoForm(), 'mensaje_exito': mensaje_exito})

    return render(request, 'contacto.html', {'formulario_contacto': formulario_contacto})