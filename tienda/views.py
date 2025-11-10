from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Categoria, Carro, ItemCarro, Pedido, ItemPedido
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# --- 1. VISTA DE INICIO (MUESTRA CATEGORÍAS) ---
def home_view(request):
    categorias = Categoria.objects.all()
    context = {
        'categorias': categorias
    }
    return render(request, 'tienda/home.html', context)

# --- 2. VISTA DE CATEGORÍA (MUESTRA PRODUCTOS) ---
def categoria_view(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)
    context = {
        'categoria': categoria,
        'productos': productos
    }
    return render(request, 'tienda/categoria_detalle.html', context)

# --- 3. AÑADIR AL CARRO (CON STOCK) ---
@login_required
def agregar_al_carro(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    carro = get_object_or_404(Carro, cliente=request.user)

    if producto.stock <= 0:
        messages.error(request, f"¡Lo sentimos! Ya no queda stock de '{producto.nombre}'.")
        return redirect('categoria_detalle', categoria_id=producto.categoria.id)

    item, created = ItemCarro.objects.get_or_create(
        carro=carro, 
        producto=producto,
        defaults={'cantidad': 1}
    )
    
    if not created:
        item.cantidad += 1
        item.save()
        
    producto.stock -= 1
    producto.save()
    
    messages.success(request, f"¡'{producto.nombre}' añadido al carro! Quedan {producto.stock} disponibles.")
    return redirect('categoria_detalle', categoria_id=producto.categoria.id)

# --- 4. REMOVER DEL CARRO (CON STOCK) ---
@login_required
def remover_del_carro(request, item_id):
    item = get_object_or_404(ItemCarro, id=item_id)
    
    if item.carro.cliente != request.user:
        messages.error(request, "Acción no permitida.")
        return redirect('ver_carro')

    producto = item.producto
    cantidad_a_devolver = item.cantidad

    producto.stock += cantidad_a_devolver
    producto.save()

    item.delete()

    messages.success(request, f"'{producto.nombre}' eliminado del carro. Stock actualizado.")
    return redirect('ver_carro')

# --- 5. VER CARRO ---
@login_required
def ver_carro(request):
    carro = get_object_or_404(Carro, cliente=request.user)
    items = carro.items.all()
    context = {
        'carro': carro,
        'items': items
    }
    return render(request, 'tienda/carro.html', context)

# --- 6. CHECKOUT (CON GUARDADO DE ITEMS Y CORRECCIÓN DE ERROR) ---
@login_required
def checkout_view(request):
    carro = get_object_or_404(Carro, cliente=request.user)
    items_del_carro = carro.items.all()
    total_del_carro = carro.total_carro

    if not items_del_carro:
        # --- ¡AQUÍ ESTABA EL ERROR! ---
        # El string debe estar en una sola línea.
        messages.error(request, "Tu carro está vacío.")
        # -------------------------------
        return redirect('ver_carro')

    if request.method == 'POST':
        direccion = request.POST.get('direccion', 'Dirección de prueba')
        
        pedido = Pedido.objects.create(
            cliente=request.user,
            direccion_despacho=direccion,
            total=total_del_carro,
            estado='Pagado'
        )
        
        for item in items_del_carro:
            ItemPedido.objects.create(
                pedido=pedido,
                producto_nombre=item.producto.nombre,
                precio_unitario=item.producto.precio,
                cantidad=item.cantidad
            )
        
        carro.items.all().delete()
        
        messages.success(request, f"¡Pedido #{pedido.id} generado exitosamente!")
        return redirect('mis_pedidos')

    context = {
        'items': items_del_carro,
        'total': total_del_carro
    }
    return render(request, 'tienda/checkout.html', context)

# --- 7. VISTA DE "MIS PEDIDOS" ---
@login_required
def mis_pedidos_view(request):
    pedidos = Pedido.objects.filter(cliente=request.user).order_by('-fecha')
    return render(request, 'tienda/mis_pedidos.html', {'pedidos': pedidos})