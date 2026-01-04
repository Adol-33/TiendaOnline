"""Vistas para la aplicación del blog."""
from django.shortcuts import render
from .models import Post, Categorias

# Create your views here.


# Blog
def blog(request)-> render:
    """Vista para la página de blog."""
    posts = Post.objects.all()
    return render(request, 'blog.html', {'posts': posts})

# Vista de categoría
def categorias(request, categoria_id) -> render:
    """Vista para la página de categoría del blog."""
    categoria = Categorias.objects.get(id=categoria_id)
    posts = Post.objects.filter(categorias=categoria)
    return render(request, 'categorias.html', {'categoria': categoria, 'post': posts})



