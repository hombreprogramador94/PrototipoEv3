from django.db import models
from django.contrib.auth.models import User

# --- 1. Modelo de Categorías ---
class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    imagen = models.ImageField(upload_to='categorias/', null=True, blank=True)

    def __str__(self):
        return self.nombre

# --- 2. Modelo de Productos ---
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.FloatField()
    stock = models.IntegerField()
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.nombre

# --- 3. Modelo de Pedidos ---
class Pedido(models.Model):
    ESTADO_CHOICES = [
        ('Pendiente', 'Pendiente de Pago'),
        ('Pagado', 'Pagado'),
        ('En Preparacion', 'En Preparación'),
        ('En Despacho', 'En Despacho'),
        ('Entregado', 'Entregado'),
        ('Cancelado', 'Cancelado'),
    ]
    
    cliente = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    direccion_despacho = models.CharField(max_length=255)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='Pendiente')
    total = models.FloatField(default=0)

    def __str__(self):
        return f"Pedido {self.id} de {self.cliente.username}"
    
    @property
    def total_formateado(self):
        return "${:,.0f}".format(self.total)

# --- 4. Modelo de Items del Pedido ---
class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, related_name='items', on_delete=models.CASCADE)
    producto_nombre = models.CharField(max_length=255)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.FloatField()
    
    def __str__(self):
        return f"{self.cantidad} x {self.producto_nombre} (Pedido {self.pedido.id})"

# --- 5. Modelo de Carro de Compras ---
class Carro(models.Model):
    cliente = models.OneToOneField(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Carro de {self.cliente.username}"

    @property
    def total_carro(self):
        # Aquí se usa el 'subtotal_item' que faltaba
        total = sum(item.subtotal_item for item in self.items.all())
        return total
    
    @property
    def total_carro_formateado(self):
        # Esta es la línea que fallaba en el traceback
        return "${:,.0f}".format(self.total_carro)

# --- 6. Modelo de Items del Carro ---
class ItemCarro(models.Model):
    carro = models.ForeignKey(Carro, related_name='items', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)

    # --- ¡ESTA ES LA PROPIEDAD QUE FALTABA! ---
    @property
    def subtotal_item(self):
        return self.producto.precio * self.cantidad
    # ---------------------------------------------

# --- 7. Modelo de Calificaciones (RF-008) ---
class Calificacion(models.Model):
    producto = models.ForeignKey(Producto, related_name='calificaciones', on_delete=models.CASCADE)
    cliente = models.ForeignKey(User, on_delete=models.CASCADE)
    puntaje = models.IntegerField(choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')])
    comentario = models.TextField(blank=True)
    
    def __str__(self):
        return f"Calificación de {self.puntaje} por {self.cliente.username} para {self.producto.nombre}"