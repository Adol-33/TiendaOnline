""""Definición de los modelos para la aplicación ServiciosApp."""

from django.db import models

# Create your models here.

class Servicio(models.Model):
    """ Tabla para la creación de servicios. """

    titulo = models.CharField('Título', max_length=100)
    contenido = models.TextField('Contenido')
    imagen = models.ImageField('Imagen', upload_to='servicios', null=True, blank=True)
    created = models.DateTimeField('Fecha de creación', auto_now_add=True)
    updated = models.DateTimeField('Fecha de actualización', auto_now=True)

    objects = models.Manager()

    class Meta:
        """ Representación de los metadatos del modelo Servicio.
        Al crear la tabla en la base de datos. """
        db_table = 'servicios'
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'
        ordering = ['created']

    def __str__(self) -> str:
        """Representación en cadena del modelo Servicio."""
        return self.titulo

    def save(self, *args, **kwargs):
        """Método para guardar el modelo Servicio.

        Estandariza campos de texto antes de guardar: elimina
        espacios sobrantes y normaliza a minúsculas donde aplica.
        """

        if self.titulo is not None:
            self.titulo = self.titulo.strip().title()

        if self.contenido is not None:
            self.contenido = self.contenido.strip()

        super().save(*args, **kwargs)




