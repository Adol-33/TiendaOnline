"""Context processor para el carro de compras.

Este archivo se agrega en settings.py en la variable TEMPLATES
en 'context_processors' para que esté disponible en todas las vistas.
"""


def importe_total_carro(request)-> dict:
    """Calcula el importe total del carro de compras."""

    total = 0

    if 'carro' in request.session:
        for _key, value in request.session['carro'].items():
            total += float(value['precio'])
    else:
        total = 0



    return {'importe_total_carro': total}

