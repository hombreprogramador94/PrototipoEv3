from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from tienda.models import Carro



# Vista para RF-001: Registro de Cliente.

def registro_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # PASO IMPORTANTE - Crear un carro de compras para el nuevo usuario. 
            Carro.objects.create(cliente=user)
            login(request, user)
            messages.success(request, "¡Registro exitoso! Bienvenido ")
            return redirect('home') 
        else:
            messages.error(request,"Error en el registro. Revisa los campos. ")
    else:
        form = UserCreationForm()
    return render(request, 'usuarios/registro.html', {'form': form})


#Vista para RF-002: Iniciar Sesión
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"Iniciaste sesión cómo {username}. ")
                return redirect('home')
            else:
                messages.error(request, "Usuario o contraseña inválidos. ")
        else:
            messages.error(request, "Usuario o contraseña inválidos. ")
    form = AuthenticationForm()
    return render(request, 'usuarios/login.html', {'form': form})

#Vista para RF-002: Cerrar Sesión
def logout_view(request):
    logout(request)
    messages.info(request, "Cerraste sesión de manera exitosa. ")
    return redirect('home')


