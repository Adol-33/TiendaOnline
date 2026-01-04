""" Modelo de datos para la aplicación TiendaApp. """
from django.db import models

# Create your models here.

class CategoriaProducto(models.Model):
    """ Tabla para la creación de categorías de productos. """

    nombre = models.CharField('Nombre de la categoría', max_length=50)
    descripcion = models.TextField('Descripción de la categoría', null=True, blank=True)
    created = models.DateTimeField('Fecha de creación', auto_now_add=True)
    updated = models.DateTimeField('Fecha de actualización', auto_now=True)

    objects = models.Manager()

    class Meta:
        """ Representación de los metadatos del modelo Categoria.
        Al crear la tabla en la base de datos. """
        db_table = 'categoria productos'
        verbose_name = 'Categoría de producto'
        verbose_name_plural = 'Categorías de productos'
        ordering = ['created']

    def __str__(self) -> str:
        """Representación en cadena del modelo Categoria."""
        return self.nombre

    def save(self, *args, **kwargs):
        """Método para guardar el modelo Categoria.

        Estandariza campos de texto antes de guardar: elimina
        espacios sobrantes y normaliza a minúsculas donde aplica.
        """

        if self.nombre is not None:
            self.nombre = self.nombre.strip().title()

        if self.descripcion is not None:
            self.descripcion = self.descripcion.strip().capitalize()

        super().save(*args, **kwargs)

class Producto(models.Model):
    """ Tabla para la creación de productos en la tienda. """

    nombre = models.CharField('Nombre del producto', max_length=100)
    categoria = models.ForeignKey(CategoriaProducto, on_delete=models.CASCADE, related_name='productos')
    descripcion = models.TextField('Descripción del producto')
    precio = models.DecimalField('Precio', max_digits=10, decimal_places=0, null=True, blank=True)
    imagen = models.ImageField('Imagen del producto', upload_to='productos', null=True, blank=True)
    disponible = models.BooleanField('Disponible', default=True)
    created = models.DateTimeField('Fecha de creación', auto_now_add=True)
    updated = models.DateTimeField('Fecha de actualización', auto_now=True)

    objects = models.Manager()

    class Meta:
        """ Representación de los metadatos del modelo Producto.
        Al crear la tabla en la base de datos. """
        db_table = 'productos'
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['created']

    def __str__(self) -> str:
        """Representación en cadena del modelo Producto."""
        return self.nombre

    def save(self, *args, **kwargs):
        """Método para guardar el modelo Producto.

        Estandariza campos de texto antes de guardar: elimina
        espacios sobrantes y normaliza a minúsculas donde aplica.
        """

        if self.nombre is not None:
            self.nombre = self.nombre.strip().title()

        if self.descripcion is not None:
            self.descripcion = self.descripcion.strip()

        if self.precio is not None:
            self.precio = round(self.precio, 0)


        super().save(*args, **kwargs)


