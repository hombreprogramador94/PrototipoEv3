# revinem_project/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 1. URL para el Panel de Admin (RF-009, RF-010)
    # Ya estaba creado. Aquí entras como Admin.
    path('admin/', admin.site.urls),
    
    # 2. URLs para Usuarios (Registro, Login, Logout)
    # Le decimos a Django que "incluya" el mapa de rutas de la app 'usuarios'
    # bajo la ruta 'cuentas/'
    path('cuentas/', include('usuarios.urls')),
    
    # 3. URLs para la Tienda (Catálogo, Carro, Pedidos)
    # Le decimos que "incluya" el mapa de rutas de la app 'tienda'
    # en la raíz del sitio (ej. http://127.0.0.1:8000/)
    path('', include('tienda.urls')),
]

if settings.DEBUG: 
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
