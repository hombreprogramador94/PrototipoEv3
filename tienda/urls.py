from django.urls import path
from . import views

urlpatterns = [
    # 1. Home (Muestra categorías)
    path('', views.home_view, name='home'),
    
    # 2. Página de Categoría (Muestra productos)
    path('categoria/<int:categoria_id>/', views.categoria_view, name='categoria_detalle'),
    
    # 3. Lógica del Carro
    path('carro/agregar/<int:producto_id>/', views.agregar_al_carro, name='agregar_al_carro'),
    path('carro/remover/<int:item_id>/', views.remover_del_carro, name='remover_del_carro'),
    path('carro/', views.ver_carro, name='ver_carro'),
    
    # 4. Lógica de Compra
    path('checkout/', views.checkout_view, name='checkout'),
    path('pedidos/', views.mis_pedidos_view, name='mis_pedidos'),
]