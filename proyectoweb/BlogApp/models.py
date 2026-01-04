
from django.db import models

# Importar modelo de usuario de Django.
from django.contrib.auth.models import User
# Create your models here.


class Categorias(models.Model):
    """ Tabla para la creación de categorías del blog. """

    nombre = models.CharField('Nombre', max_length=50)
    created = models.DateTimeField('Fecha de creación', auto_now_add=True)
    updated = models.DateTimeField('Fecha de actualización', auto_now=True)

    objects = models.Manager()

    class Meta:
        """ Representación de los metadatos del modelo Categorias.
        Al crear la tabla en la base de datos. """
        db_table = 'categorias'
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['created']

    def __str__(self) -> str:
        """Representación en cadena del modelo Categorias."""
        return self.nombre

    def save(self, *args, **kwargs):
        """Método para guardar el modelo Categorias.

        Estandariza campos de texto antes de guardar: elimina
        espacios sobrantes y normaliza a minúsculas donde aplica.
        """

        if self.nombre is not None:
            self.nombre = self.nombre.strip().title()

        super().save(*args, **kwargs)

class Post(models.Model):
    """ Tabla para la creación de posts del blog. """
    titulo = models.CharField('Título', max_length=100)
    contenido = models.TextField('Contenido')
    imagen = models.ImageField('Imagen', upload_to='blog', null=True, blank=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    categorias = models.ManyToManyField(Categorias, verbose_name='Categorías', blank=True)
    created = models.DateTimeField('Fecha de creación', auto_now_add=True)
    updated = models.DateTimeField('Fecha de actualización', auto_now=True)

    objects = models.Manager()

    class Meta:
        """ Representación de los metadatos del modelo Post.
        Al crear la tabla en la base de datos. """
        db_table = 'posts'
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
        ordering = ['created']

    def __str__(self) -> str:
        """Representación en cadena del modelo Post."""
        return self.titulo

    def save(self, *args, **kwargs):
        """Método para guardar el modelo Post.

        Estandariza campos de texto antes de guardar: elimina
        espacios sobrantes y normaliza a minúsculas donde aplica.
        """

        if self.titulo is not None:
            self.titulo = self.titulo.strip().title()

        if self.contenido is not None:
            self.contenido = self.contenido.strip()

        super().save(*args, **kwargs)