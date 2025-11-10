# usuarios/urls.py
from django.urls import path
from . import views # Importa las vistas de la app 'usuarios'

urlpatterns = [
    # URL para RF-001: Registro
    path('registro/', views.registro_view, name='registro'),
    
    # URL para RF-002: Iniciar Sesión
    path('login/', views.login_view, name='login'),
    
    # URL para RF-002: Cerrar Sesión
    path('logout/', views.logout_view, name='logout'),
]