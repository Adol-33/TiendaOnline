""" Vistas de la aplicación de autenticación. """
from django.shortcuts import render, redirect
from django.views.generic import View
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


# Create your views here.

class ArregloUserName(UserCreationForm):
    """ Clase para arreglar el formato del nombre de usuario. """

    def clean_username(self):
        """ Método para limpiar y formatear el nombre de usuario. """
        username = self.cleaned_data['username'].strip()
        return username



class RegistroForm(View):
    """ Vista para el formulario de registro de usuario. """

    def get(self, request):
        """ Método GET para mostrar el formulario de registro. """
        form = ArregloUserName() # Crear una instancia vacía del formulario.
        return render(request, 'registro/registro.html', {'form': form})

    def post(self, request):
        """ Método POST para procesar el formulario de login. """
        form = ArregloUserName(data=request.POST) # Cargar datos del formulario con los datos enviados por el usuario.
        if form.is_valid():
            # Aquí se podría autenticar al usuario
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            # Lógica de autenticación aquí

            form.save()  # Guardar el nuevo usuario

            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('ProyectoWebApp:home')
        else:
            for field, error in form.errors.items():
                for e in error:
                    messages.error(request, f"Error en {field}: {e}")

        return render(request, 'registro/registro.html', {'form': form})

def login_view(request):
    """ Vista para el formulario de login de usuario. """
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('ProyectoWebApp:home')
            else:
                messages.error(request, "Nombre de usuario o contraseña incorrectos.")
        else:
            messages.error(request, "Nombre de usuario o contraseña incorrectos.")
    else:
        form = AuthenticationForm()

    return render(request, 'login/login.html', {'form': form})


def logout_view(request):
    """ Vista para cerrar sesión del usuario. """
    logout(request)
    return redirect('ProyectoWebApp:home')

