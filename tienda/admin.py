from django.contrib import admin
from .models import Producto, Pedido, Calificacion, Carro, ItemCarro, Categoria

# --- 2. REGISTRA LA NUEVA CATEGORÍA ---
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)

# RF-009: Administrar Catálogo
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock')
    list_filter = ('categoria',)
    search_fields = ('nombre',)

# RF-010: Visualizar Pedidos
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha', 'estado')
    list_filter = ('estado', 'fecha')

# (Otros modelos que quieras ver en el admin)
admin.site.register(Calificacion)
admin.site.register(Carro)
admin.site.register(ItemCarro)