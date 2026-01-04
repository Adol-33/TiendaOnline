

class Carro:
    """ Clase para manejar el carro de compras en la sesión del usuario. """
    def __init__(self, request):
        self.request = request
        self.session = request.session # Obtener la sesión del usuario.
        carro = self.session.get("carro") # Obtener el carro de la sesión.
        if not carro: # Si no existe un carro en la sesión.
            carro = {} # Si no hay carro en la sesión, crear uno nuevo.
            self.session["carro"] = carro # Guardar el carro en la sesión.
        self.carro = carro

    def guardar_carro(self):
        """ Guarda el estado actual del carro en la sesión. """
        self.session["carro"] = self.carro # carro es un diccionario.
        self.session.modified = True # Marcar la sesión como modificada para que se guarde.

    def agregar(self, producto):
        """ Agrega un producto al carro de compras o actualiza su cantidad. """
        id_ = str(producto.id)
        if id_ not in self.carro:
            self.carro[id_] = {
                "producto_id": producto.id,
                "nombre": producto.nombre,
                "precio": str(producto.precio),
                "cantidad": 1,
                "imagen": producto.imagen.url,
            }
        else:
            self.carro[id_]["cantidad"] += 1
            self.carro[id_]["precio"] = str(
                                float(self.carro[id_]["precio"]) + float(producto.precio))
        self.guardar_carro()


    def eliminar(self, producto):
        """ Elimina un producto del carro de compras. """
        id_ = str(producto.id)
        if id_ in self.carro:
            del self.carro[id_]
            self.guardar_carro()

    def restar(self, producto):
        """ Resta una unidad de un producto en el carro de compras. """
        id_ = str(producto.id)
        if id_ in self.carro:
            self.carro[id_]["cantidad"] -= 1
            self.carro[id_]["precio"] = str(
                                float(self.carro[id_]["precio"]) - float(producto.precio))
            if self.carro[id_]["cantidad"] <= 0:
                self.eliminar(producto)
            else:
                self.guardar_carro()

    def limpiar(self):
        """ Limpia el carro de compras. """
        self.session["carro"] = {}
        self.session.modified = True