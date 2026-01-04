""" Views de la aplicación de pedidos. """
# Importaciones de Django
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Importación para renderizar plantillas a cadenas de texto
from django.template.loader import render_to_string
from django.utils.html import strip_tags
# Importaciones de Django
from django.core.mail import send_mail
from django.conf import settings
# Importaciones locales
from CarroApp.carro import Carro
from .models import Pedido, LineaPedido



# Create your views here.


@login_required(login_url='login_usuario')
def procesar_pedidos(request):
    """Vista para la página de pedidos."""

    # Obtener el carro de la sesión.
    carro = Carro(request)

    # Si el carro está vacío, redirigir a la tienda.
    if not carro.carro:
        messages.error(request, "El carro está vacío. Agrega productos antes de procesar el pedido.")
        return redirect("tienda")

    # Crear un nuevo pedido para el usuario autenticado.
    pedido = Pedido.objects.create(user=request.user)

    # Lista para almacenar las líneas de pedido.
    lineas_pedido = []

    # Calcular el importe total del carro
    importe_total_carro = 0

    # Crear una línea de pedido para cada ítem en el carro.
    for key, value in carro.carro.items():
        # Sumar al total
        importe_total_carro += float(value['precio'])

        # Agregar una nueva línea de pedido a la lista.
        lineas_pedido.append(LineaPedido(
            producto_id=key,
            cantidad=value['cantidad'],
            user = request.user,
            pedido=pedido
        ))

    # Guardar todas las líneas de pedido en la base de datos de una sola vez.
    LineaPedido.objects.bulk_create(lineas_pedido)

    # Limpiar el carro después de procesar el pedido.
    carro.limpiar()

    # Enviar correo de confirmación (función definida en utils.py)
    eviar_email_pedido(pedido=pedido,
                       lineas_pedido=lineas_pedido,
                       email_usuario=request.user.email,
                       nombre=request.user.username,
                       importe_total_carro=importe_total_carro)

    # Mensaje de confirmación para el usuario.
    #message = "El pedido se ha procesado correctamente."

    # Renderizar la plantilla de pedidos con el mensaje.
    return render(request, 'emails/pedido_email.html', {
        'pedido': pedido,
        'lineas_pedido': lineas_pedido,
        'nombre': request.user.username,
        'importe_total_carro': importe_total_carro
    })



def eviar_email_pedido(**kwargs)-> None:
    """Función para enviar un correo de confirmación de pedido al usuario."""

    # Definir el asunto del correo electrónico.
    asunto = 'Gracías por su pedido.'

    # Renderizar la plantilla de correo electrónico con los detalles del pedido.
    mensaje = render_to_string('emails/pedido_email.html',
                               {'pedido': kwargs.get('pedido'),
                                'lineas_pedido': kwargs.get('lineas_pedido'),
                                'nombre': kwargs.get('nombre'),
                                'importe_total_carro': kwargs.get('importe_total_carro')})

    # Convertir el contenido HTML a texto plano.
    mensaje_texto = strip_tags(mensaje)
    # Enviar el correo electrónico.
    send_mail(
        subject = asunto,
        message = mensaje_texto,
        from_email = settings.EMAIL_HOST_USER,
        recipient_list = [kwargs.get('email_usuario')],
        html_message= mensaje,
        fail_silently = False,
    )




